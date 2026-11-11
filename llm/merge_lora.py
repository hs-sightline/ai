"""LoRA 어댑터를 기본 모델에 병합해 마음AI 양자화용 모델 폴더를 만든다.

SIGHTLINE_TASK=help_request python merge_lora.py --adapter adapter --out merged
→ help_request/merged/ (config.json, model.safetensors, 토크나이저, MODEL_INFO.md)
병합 뒤 `python evaluate.py --model merged`로 어댑터와 같은 점수가 나오는지 확인하고 올린다.
"""
import argparse
import json
import shutil

import torch

from prompting import BASE_MODEL, NEW_TOKENS, ROOT, TASK, load_finetuned, prompt, spec

p = argparse.ArgumentParser()
p.add_argument('--adapter', default='adapter')
p.add_argument('--out', default='merged')
p.add_argument('--dtype', default='bfloat16', choices=['bfloat16', 'float16', 'float32'],
               help='기본 모델(Llama 3.2 1B)이 bfloat16으로 배포되어 기본값도 같게 둔다')
args = p.parse_args()

adapter, out = ROOT / args.adapter, ROOT / args.out
tok, model = load_finetuned(adapter)  # float32로 불러와 merge_and_unload까지 한다
model = model.to(getattr(torch, args.dtype))

left = [k for k in model.state_dict() if 'lora_' in k or 'trainable_tokens' in k]
assert not left, f'병합되지 않은 어댑터 가중치가 남았다: {left[:3]}'
assert model.get_input_embeddings().weight.shape[0] == len(tok), '임베딩 행 수와 토크나이저 크기가 다르다'

if out.exists(): shutil.rmtree(out)
model.save_pretrained(out, safe_serialization=True)
tok.save_pretrained(out)

train_args = json.loads((adapter / 'train_args.json').read_text(encoding='utf-8')) if (adapter / 'train_args.json').exists() else {}
ids = tok.convert_tokens_to_ids(NEW_TOKENS)
rows = '\n'.join(f"| `{f['token']}` | {tok.convert_tokens_to_ids(f['token'])} | {f['name']} | {f['summary']} |" for f in spec.FUNCTIONS)
query, answer = ('살려주세요 다리를 다쳤어요', '<maum_0>(situation=2, who=1)<maum_end>') if TASK == 'help_request' else ('오늘 검토 안 한 낙상 후보 보여줘', '<maum_1>(event_type=1, time_range=2, review_status=1, location=-1)<maum_end>')
example = prompt(query)
info = f"""# Sightline {'구조 요청' if TASK == 'help_request' else '음성 명령'} 기능 호출 모델 (LoRA 병합본)

- 기본 모델: Llama-3.2-1B-Instruct (`{train_args.get('base', BASE_MODEL.name)}`)
- 학습: LoRA r={train_args.get('rank', '?')}, {train_args.get('epochs', '?')} epoch, {train_args.get('examples', '?')}문장, {train_args.get('steps', '?')} step
- 저장: LoRA를 원본 가중치에 병합(merge_and_unload)한 단일 모델, {args.dtype}, safetensors
- 어휘: 원본 128,256개 + 기능 토큰 {len(NEW_TOKENS)}개 = {len(tok):,}개 (토큰 id {ids[0]}~{ids[-1]})

## 기능 토큰

| 토큰 | id | 기능 | 설명 |
|---|---|---|---|
{rows}
| `{spec.END}` | {tok.convert_tokens_to_ids(spec.END)} | 호출 끝 | |

## 입력 형식

Llama 3 채팅 형식, system은 비워 둔다. 출력은 `<maum_N>(인자=값, ...)<maum_end>` 한 줄이다.

```
{example}
```
→ 정답 예: `{answer}`
"""
(out / 'MODEL_INFO.md').write_text(info, encoding='utf-8')

size = sum(f.stat().st_size for f in out.iterdir()) / 1e9
print(f'{out} 저장 완료 · {size:.2f} GB · 어휘 {len(tok)} · {args.dtype}')
