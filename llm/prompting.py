"""학습·평가가 같이 쓰는 프롬프트 형식과 토크나이저 준비."""
import importlib
import json
import os
from pathlib import Path

LLM_DIR = Path(__file__).resolve().parent
# SIGHTLINE_TASK=help_request 이면 llm/help_request/ 의 명세(spec.py)와 dataset/ 으로 학습·평가한다.
TASK = os.environ.get('SIGHTLINE_TASK', '')
spec = importlib.import_module(f'{TASK}.spec' if TASK else 'spec')
ROOT = LLM_DIR / TASK if TASK else LLM_DIR
BASE_MODEL = LLM_DIR.parent / 'models' / 'llama-3.2-1b-instruct'
NEW_TOKENS = spec.TOKENS + [spec.END]

# 마음AI 특강2 p8-11의 chat template(octopusv2) 지시문을 그대로 쓴다.
INSTRUCTION = 'Below is the query from the users, please choose the correct function and generate the parameters to call the function.'
TRAIN_SYSTEM = ''

# 학습 전 기본 모델은 기능 설명과 예시를 모두 줘야 형식이라도 맞출 수 있다.
BASE_SYSTEM = spec.SYSTEM_PROMPT + '\n출력 형식: <maum_N>(인자=값, ...)<maum_end> 한 줄만 쓴다. 언급 없는 값은 -1.\n' + '\n'.join(
    f"{f['token']} {f['name']}: {f['summary']}. 인자: " + '; '.join(f'{k} = {v}' for k, v in f['args'].items())
    for f in spec.FUNCTIONS) + spec.BASE_EXAMPLES


def prompt(query, system=TRAIN_SYSTEM):
    """Llama 3 채팅 형식. 기본 chat template의 날짜 머리말은 넣지 않는다."""
    return ('<|begin_of_text|><|start_header_id|>system<|end_header_id|>\n\n' + system + '<|eot_id|>'
            '<|start_header_id|>user<|end_header_id|>\n\n' + query + '<|eot_id|>'
            '<|start_header_id|>assistant<|end_header_id|>\n\n')


def load_jsonl(path):
    return [json.loads(line) for line in Path(path).read_text(encoding='utf-8').splitlines() if line.strip()]


def add_function_tokens(tokenizer, model=None):
    """<maum_N>, <maum_end>를 특수 토큰으로 추가하고 임베딩을 글자 조각 평균으로 초기화한다."""
    import torch
    pieces = {t: tokenizer(t, add_special_tokens=False)['input_ids'] for t in NEW_TOKENS}
    tokenizer.add_special_tokens({'additional_special_tokens': NEW_TOKENS})
    ids = tokenizer.convert_tokens_to_ids(NEW_TOKENS)
    if model is not None:
        model.resize_token_embeddings(len(tokenizer), mean_resizing=False)
        emb = model.get_input_embeddings().weight
        with torch.no_grad():
            for t, i in zip(NEW_TOKENS, ids):
                emb[i] = emb[pieces[t]].mean(0)
    return ids


def load_finetuned(adapter_dir, dtype=None):
    """기본 모델 + LoRA 어댑터를 불러와 병합한다.

    어댑터에는 LoRA 가중치와 새 토큰 8개의 학습량만 들어 있다(임베딩 전체 복사본은 뺐다).
    새 토큰 행은 학습 때와 같은 방식(글자 조각 평균)으로 다시 만든 뒤 어댑터를 얹는다.
    """
    import torch
    from peft import PeftModel
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(BASE_MODEL)
    model = AutoModelForCausalLM.from_pretrained(BASE_MODEL, dtype=dtype or torch.float32)
    add_function_tokens(tok, model)
    model = PeftModel.from_pretrained(model, adapter_dir).merge_and_unload()
    return tok, model
