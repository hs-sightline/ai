"""Llama-3.2-1B-Instruct LoRA 파인튜닝 (CPU에서도 돌도록 짧은 프롬프트·작은 배치).

python train_lora.py --epochs 2 --out adapter
학습 손실은 assistant 출력(기능 호출 + <|eot_id|>)에만 건다.
"""
import argparse
import json
import math
import random
import time
from pathlib import Path

import torch
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer

from prompting import BASE_MODEL, ROOT, add_function_tokens, load_jsonl, prompt

p = argparse.ArgumentParser()
p.add_argument('--epochs', type=float, default=2)
p.add_argument('--batch', type=int, default=16)
p.add_argument('--lr', type=float, default=2e-4)
p.add_argument('--rank', type=int, default=16)
p.add_argument('--with-space', type=float, default=0.25, help='띄어쓰기 변이 시트에서 섞을 비율')
p.add_argument('--out', default='adapter')
p.add_argument('--threads', type=int, default=0)
p.add_argument('--limit', type=int, default=0, help='빠른 점검용 학습 문장 수 제한')
args = p.parse_args()

torch.manual_seed(0); rng = random.Random(0)
device = 'cuda' if torch.cuda.is_available() else 'cpu'  # Colab GPU가 있으면 GPU로 학습
if args.threads: torch.set_num_threads(args.threads)
out = ROOT / args.out; out.mkdir(exist_ok=True)

tok = AutoTokenizer.from_pretrained(BASE_MODEL)
tok.pad_token = '<|finetune_right_pad_id|>'
model = AutoModelForCausalLM.from_pretrained(BASE_MODEL, torch_dtype=torch.float32)
new_ids = add_function_tokens(tok, model)
model.to(device)

config = LoraConfig(r=args.rank, lora_alpha=args.rank * 2, lora_dropout=0.05, task_type='CAUSAL_LM',
                    target_modules=['q_proj', 'k_proj', 'v_proj', 'o_proj', 'gate_proj', 'up_proj', 'down_proj'],
                    trainable_token_indices={'embed_tokens': new_ids})
model = get_peft_model(model, config)
model.print_trainable_parameters()

train = load_jsonl(ROOT / 'dataset' / 'train.jsonl')
space = load_jsonl(ROOT / 'dataset' / 'with_space.jsonl')
train += rng.sample(space, int(len(space) * args.with_space))
if args.limit: train = rng.sample(train, args.limit)


def encode(row):
    p_ids = tok(prompt(row['query']), add_special_tokens=False)['input_ids']
    a_ids = tok(row['output'] + '<|eot_id|>', add_special_tokens=False)['input_ids']
    return p_ids + a_ids, [-100] * len(p_ids) + a_ids


examples = [encode(r) for r in train]
print(f'학습 문장 {len(examples)}개, 평균 토큰 {sum(len(x) for x, _ in examples) / len(examples):.1f}', flush=True)

steps_per_epoch = math.ceil(len(examples) / args.batch)
total = math.ceil(steps_per_epoch * args.epochs)
opt = torch.optim.AdamW([q for q in model.parameters() if q.requires_grad], lr=args.lr, weight_decay=0.0)
warmup = max(1, int(total * 0.05))
sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1, (s + 1) / warmup) * 0.5 * (1 + math.cos(math.pi * min(1, s / total))))


def batches():
    while True:
        order = list(range(len(examples))); rng.shuffle(order)
        # 길이가 비슷한 문장끼리 묶어 패딩 낭비를 줄인다.
        chunks = [order[i:i + args.batch * 20] for i in range(0, len(order), args.batch * 20)]
        for c in chunks:
            c.sort(key=lambda i: len(examples[i][0]))
            group = [c[i:i + args.batch] for i in range(0, len(c), args.batch)]
            rng.shuffle(group)
            yield from group


log = (out / 'train_log.jsonl').open('w', encoding='utf-8')
model.train(); start = time.time(); it = batches(); running = []
for step in range(1, total + 1):
    idx = next(it); width = max(len(examples[i][0]) for i in idx)
    ids = torch.full((len(idx), width), tok.pad_token_id); labels = torch.full((len(idx), width), -100); mask = torch.zeros((len(idx), width), dtype=torch.long)
    for j, i in enumerate(idx):
        x, y = examples[i]
        ids[j, :len(x)] = torch.tensor(x); labels[j, :len(y)] = torch.tensor(y); mask[j, :len(x)] = 1
    loss = model(input_ids=ids.to(device), attention_mask=mask.to(device), labels=labels.to(device)).loss
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step(); sched.step(); opt.zero_grad()
    running.append(loss.item())
    if step % 10 == 0 or step == total:
        el = time.time() - start
        rec = {'step': step, 'total': total, 'epoch': round(step / steps_per_epoch, 2), 'loss': round(sum(running) / len(running), 4),
               'lr': sched.get_last_lr()[0], 'elapsed_min': round(el / 60, 1), 'eta_min': round(el / step * (total - step) / 60, 1)}
        print(json.dumps(rec, ensure_ascii=False), flush=True); log.write(json.dumps(rec) + '\n'); log.flush(); running = []
    if step % steps_per_epoch == 0 or step == total:
        model.save_pretrained(out, save_embedding_layers=False); tok.save_pretrained(out)  # 임베딩 전체 복사본(2GB)은 저장하지 않는다

(out / 'train_args.json').write_text(json.dumps({**vars(args), 'examples': len(examples), 'steps': total,
                                                 'minutes': round((time.time() - start) / 60, 1), 'base': 'unsloth/Llama-3.2-1B-Instruct', 'device': device},
                                                ensure_ascii=False, indent=2), encoding='utf-8')
print('saved', out)
