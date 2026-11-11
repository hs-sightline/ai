"""기본 모델(학습 전)과 LoRA 모델을 같은 평가셋으로 채점한다.

python evaluate.py --adapter adapter --sets eval boundary eval_new_location
python evaluate.py --base   (학습 전 기본 모델, 기능 설명이 긴 프롬프트 사용)
python evaluate.py --model merged   (merge_lora.py로 병합한 모델 폴더, 마음AI 업로드 전 확인용)
결과: results/<이름>/summary.json, incorrect_results.json, predictions.jsonl
"""
import argparse
import json
import time
from collections import Counter, defaultdict
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from prompting import BASE_MODEL, BASE_SYSTEM, ROOT, TRAIN_SYSTEM, load_finetuned, load_jsonl, prompt, spec

p = argparse.ArgumentParser()
p.add_argument('--adapter', default='')
p.add_argument('--base', action='store_true')
p.add_argument('--model', default='', help='병합한 모델 폴더 (ROOT 기준 상대 경로 또는 절대 경로)')
p.add_argument('--sets', nargs='+', default=['eval', 'boundary', 'eval_new_location'], help='help_request는 eval boundary')
p.add_argument('--batch', type=int, default=16)
p.add_argument('--name', default='')
p.add_argument('--limit', type=int, default=0)
args = p.parse_args()

name = args.name or ('base' if args.base else Path(args.model).name if args.model else args.adapter)
out = ROOT / 'results' / name; out.mkdir(parents=True, exist_ok=True)

if args.model:
    merged = ROOT / args.model
    tok = AutoTokenizer.from_pretrained(merged)
    model = AutoModelForCausalLM.from_pretrained(merged, dtype=torch.float32)
    system = TRAIN_SYSTEM
elif args.adapter:
    tok, model = load_finetuned(ROOT / args.adapter)
    system = TRAIN_SYSTEM
else:
    tok = AutoTokenizer.from_pretrained(BASE_MODEL)
    model = AutoModelForCausalLM.from_pretrained(BASE_MODEL, dtype=torch.float32)
    system = BASE_SYSTEM
device = 'cuda' if torch.cuda.is_available() else 'cpu'
model.to(device).eval()
tok.pad_token = '<|finetune_right_pad_id|>'; tok.padding_side = 'left'
# Parallel(호출 2개)이 있어 <maum_end>에서 멈추지 않고 <|eot_id|>까지 생성한 뒤 마지막 <maum_end>까지만 쓴다.
stop = [tok.convert_tokens_to_ids('<|eot_id|>'), tok.convert_tokens_to_ids('<|end_of_text|>')]


def generate(queries):
    enc = tok([prompt(q, system) for q in queries], return_tensors='pt', padding=True, add_special_tokens=False).to(device)
    with torch.no_grad():
        gen = model.generate(**enc, max_new_tokens=48, do_sample=False, eos_token_id=stop, pad_token_id=tok.pad_token_id)
    texts = tok.batch_decode(gen[:, enc['input_ids'].shape[1]:], skip_special_tokens=False)
    cleaned = []
    for t in texts:
        t = t.replace('<|eot_id|>', '').replace('<|finetune_right_pad_id|>', '').strip()
        t = t.splitlines()[0].strip() if t else t
        if '<maum_end>' in t: t = t[:t.rindex('<maum_end>') + len('<maum_end>')]
        cleaned.append(t)
    return cleaned


def score(gold, pred):
    """정확 일치, 기능(토큰 순서) 일치, 인자 일치 수. Parallel은 호출 순서대로 비교한다."""
    gc = [spec.parse(c) for c in spec.split_calls(gold)]
    pc = [spec.parse(c) for c in spec.split_calls(pred)]
    n_args = sum(len(a) for _, a in gc)
    ok = bool(pc) and ''.join(spec.split_calls(pred)) == pred and all(pc)
    if not ok: return {'exact': False, 'function': False, 'args': 0, 'n_args': n_args, 'format': False}
    same_fn = [t for t, _ in gc] == [t for t, _ in pc]
    hit = sum(p[1].get(k) == v for g, p in zip(gc, pc) for k, v in g[1].items()) if same_fn else 0
    return {'exact': gold == pred, 'function': same_fn, 'args': hit, 'n_args': n_args, 'format': True}


summary = {'model': name, 'system_prompt': system, 'sets': {}}
for s in args.sets:
    rows = load_jsonl(ROOT / 'dataset' / f'{s}.jsonl')
    if args.limit: rows = rows[:args.limit]
    start = time.time(); preds = []
    for i in range(0, len(rows), args.batch):
        preds += generate([r['query'] for r in rows[i:i + args.batch]])
        print(f'{s} {min(i + args.batch, len(rows))}/{len(rows)}', flush=True)
    per_fn = defaultdict(Counter); wrong = []; confusion = Counter()
    with (out / f'predictions_{s}.jsonl').open('w', encoding='utf-8') as f:
        for r, pr in zip(rows, preds):
            sc = score(r['output'], pr); fn = spec.fn_key(r['output'])
            per_fn[fn]['n'] += 1; per_fn[fn]['exact'] += sc['exact']; per_fn[fn]['function'] += sc['function']
            per_fn[fn]['args'] += sc['args']; per_fn[fn]['n_args'] += sc['n_args']; per_fn[fn]['format'] += sc['format']
            pf = spec.fn_key(pr) if sc['format'] else '형식 오류'
            confusion[(fn, pf)] += 1
            f.write(json.dumps({**r, 'pred': pr, **sc}, ensure_ascii=False) + '\n')
            if not sc['exact']: wrong.append({'set': s, 'query': r['query'], 'gold': r['output'], 'pred': pr, 'detail': r.get('detail'), 'rule': r.get('rule')})
    tot = Counter()
    for c in per_fn.values(): tot.update(c)
    pct = lambda a, b: round(100 * a / b, 1) if b else None
    summary['sets'][s] = {
        'n': tot['n'], 'exact_match': pct(tot['exact'], tot['n']), 'function_acc': pct(tot['function'], tot['n']),
        'arg_acc': pct(tot['args'], tot['n_args']), 'format_ok': pct(tot['format'], tot['n']),
        'sec_per_query': round((time.time() - start) / len(rows), 2),
        'per_function': {fn: {'n': c['n'], 'exact_match': pct(c['exact'], c['n']), 'function_acc': pct(c['function'], c['n']),
                              'arg_acc': pct(c['args'], c['n_args'])} for fn, c in sorted(per_fn.items())},
        'confusion': {f'{a}->{b}': n for (a, b), n in sorted(confusion.items()) if a != b},
    }
    existing = json.loads((out / 'incorrect_results.json').read_text(encoding='utf-8')) if (out / 'incorrect_results.json').exists() and s != args.sets[0] else []
    (out / 'incorrect_results.json').write_text(json.dumps(existing + wrong, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({k: v for k, v in summary['sets'][s].items() if k != 'per_function'}, ensure_ascii=False), flush=True)
(out / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding='utf-8')
