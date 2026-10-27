"""Fine-tuned sLLM (llm/adapter) turns a Korean question into a <maum_N> call; this module executes it.

The model only chooses the function and arguments. Every number, record and sentence in the answer comes
from the live snapshot or the local DB. Off by default (heavy on a laptop CPU): set SIGHTLINE_LLM=1 to enable. If the model is missing, disabled or returns an
unparsable call, the caller falls back to the rule-based assistant.
"""
import os
import sys
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .assistant import answer_query, compact_record
from .incidents import LABELS

ROOT = Path(__file__).resolve().parents[1]
LLM_DIR = ROOT / 'llm'
sys.path.insert(0, str(LLM_DIR))
import spec  # noqa: E402  (llm/spec.py: 출력 형식의 단일 원본)

KST = timezone(timedelta(hours=9))
EVENT_KIND = {'1': 'fall_candidate', '2': 'long_presence', '3': 'zone_occupancy'}
STATUS = {'1': 'unreviewed', '2': 'attention', '3': 'resolved'}
STATUS_LABEL = {'unreviewed': '미확인', 'attention': '확인 중', 'resolved': '처리 완료'}
REF_LABEL = {'1': '선택한 기록', '2': '가장 최근 기록', '3': '목록 첫 번째 기록', '4': '목록 두 번째 기록', '5': '목록 세 번째 기록'}
REJECT = {
    '1': '관제 화면과 감지 기록에 대한 질문만 도와드릴 수 있어요. 무엇을 물어볼 수 있는지 알고 싶으면 사용법을 물어보세요.',
    '2': '사람의 신원이나 이름은 확인하지 않습니다. 필요한 장면은 열어 드릴 수 있어요.',
    '3': '사고 여부는 관리자가 장면을 보고 판단해야 합니다. 신고가 필요하면 직접 연락해 주세요. 근거 장면은 열어 드릴 수 있어요.',
    '4': '삭제, 메모, 설정 변경, 여러 건 일괄 변경은 음성으로 하지 않습니다. 기록 화면에서 직접 해 주세요. 한 건의 조치 상태 변경은 음성으로 요청할 수 있어요.',
    '5': '잘 알아듣지 못했어요. 다시 한번 말씀해 주세요.',
}


class Router:
    """Lazy-loads Llama-3.2-1B + LoRA once, then generates one call per question."""

    def __init__(self):
        self.lock = threading.Lock(); self.model = None; self.tok = None; self.error = None; self.loading = False
        self.last_list = []  # 마지막 기록 조회 결과(목록 n번째 지칭용)

    def available(self):
        return (os.environ.get('SIGHTLINE_LLM', '0') == '1' and (LLM_DIR / 'adapter' / 'adapter_model.safetensors').exists()
                and (ROOT / 'models' / 'llama-3.2-1b-instruct' / 'config.json').exists())

    def info(self):
        return {'available': self.available(), 'loaded': self.model is not None, 'loading': self.loading, 'error': self.error,
                'model': 'Llama-3.2-1B-Instruct + LoRA (llm/adapter)'}

    def load(self):
        with self.lock:
            if self.model is not None or not self.available():
                return self.model is not None
            self.loading = True
            try:
                import torch
                from prompting import load_finetuned
                torch.set_num_threads(min(6, os.cpu_count() or 1))
                self.tok, model = load_finetuned(LLM_DIR / 'adapter')
                self.model = model.eval()
            except Exception as exc:  # 모델이 없거나 깨져도 규칙 처리로 계속 동작해야 한다
                self.error = str(exc)[:300]
            finally:
                self.loading = False
            return self.model is not None

    def preload(self):
        if self.available():
            threading.Thread(target=self.load, daemon=True).start()

    def generate(self, question):
        if not self.load():
            return None
        import torch
        from prompting import prompt
        with self.lock, torch.no_grad():
            enc = self.tok(prompt(question), return_tensors='pt', add_special_tokens=False)
            out = self.model.generate(**enc, max_new_tokens=48, do_sample=False, pad_token_id=self.tok.convert_tokens_to_ids('<|finetune_right_pad_id|>'),
                                      eos_token_id=[self.tok.convert_tokens_to_ids('<|eot_id|>'), self.tok.convert_tokens_to_ids('<|end_of_text|>')])
        text = self.tok.decode(out[0, enc['input_ids'].shape[1]:], skip_special_tokens=False).replace('<|eot_id|>', '').strip()
        return text[:text.rindex(spec.END) + len(spec.END)] if spec.END in text else text


router = Router()


def risk_records(items):
    return [i for i in items if i['analysis'].get('live') and i['analysis'].get('event_kind') != 'scene_description']


def kind_of(item):
    return item['analysis'].get('event_kind') or 'zone_occupancy'


def in_range(item, code, now):
    t = datetime.fromisoformat(item['created_at']).astimezone(KST); today = now.date()
    return {'2': t.date() == today, '3': t.date() == today - timedelta(days=1), '4': t >= now - timedelta(hours=1),
            '5': t.date() >= today - timedelta(days=today.weekday())}.get(code, True)


def find_records(items, event_type='-1', time_range='-1', review_status='-1', location='-1', now=None):
    now = now or datetime.now(KST)
    rows = risk_records(items)
    if event_type in EVENT_KIND: rows = [i for i in rows if kind_of(i) == EVENT_KIND[event_type]]
    rows = [i for i in rows if in_range(i, time_range, now)]
    if review_status == '1': rows = [i for i in rows if i['status'] != 'resolved']
    if review_status == '2': rows = [i for i in rows if i['status'] == 'resolved']
    if location != '-1': rows = [i for i in rows if location.replace(' ', '') in i['location'].replace(' ', '')]
    return sorted(rows, key=lambda i: i['created_at'], reverse=True)


def josa(word, batchim, plain):
    """받침 유무에 맞는 조사를 붙인다(은/는, 을/를, 으로/로)."""
    last = word[-1] if word else ''
    has = '가' <= last <= '힣' and (ord(last) - 0xAC00) % 28 != 0
    if plain == '로' and has and (ord(last) - 0xAC00) % 28 == 8:  # ㄹ 받침은 '로'
        return word + plain
    return word + (batchim if has else plain)


def describe(item):
    t = datetime.fromisoformat(item['created_at']).astimezone(KST)
    return f"{t.month}월 {t.day}일 {t.hour}시 {t.minute}분 {item['location']}의 {LABELS.get(kind_of(item), '감지 기록')}"


def resolve(ref, items, selected_id):
    """event_ref → 기록. 지칭할 기록이 없으면 (None, 되묻는 문장)."""
    rows = risk_records(items)
    if ref == '1':
        hit = next((i for i in rows if i['id'] == selected_id), None)
        return (hit, None) if hit else (None, '어떤 기록인지 먼저 선택하거나, 가장 최근 기록 또는 목록 첫 번째 기록처럼 말씀해 주세요.')
    if ref == '2':
        rows = sorted(rows, key=lambda i: i['created_at'], reverse=True)
        return (rows[0], None) if rows else (None, '저장된 감지 기록이 없습니다.')
    index = int(ref) - 3
    if index >= len(router.last_list):
        return None, '먼저 기록 목록을 조회해 주세요. 예를 들어 오늘 낙상 후보 보여줘 라고 말씀하시면 됩니다.'
    hit = next((i for i in rows if i['id'] == router.last_list[index]), None)
    return (hit, None) if hit else (None, '그 기록을 찾지 못했습니다. 목록을 다시 조회해 주세요.')


def reason_text(item):
    analysis = item['analysis']; incident = (analysis.get('live') or {}).get('incident') or {}
    ev = incident.get('evidence') or {}; parts = [analysis.get('text', '')]
    if 'hip_drop_body_heights' in ev:
        parts.append(f"골반은 키의 {ev['hip_drop_body_heights']:.0%}, 어깨는 {ev['shoulder_drop_body_heights']:.0%}만큼 내려갔고 수평 자세가 {ev.get('horizontal_seconds', 0)}초 이어졌습니다.")
    elif 'horizontal_seconds' in ev:
        parts.append(f"수평 자세가 {ev['horizontal_seconds']}초 이어졌습니다.")
    if 'observed_seconds' in ev:
        parts.append(f"구역 안에서 {ev['observed_seconds']}초 동안 관측됐습니다.")
    parts.append('규칙으로 찾은 후보이므로 실제 상황은 장면을 보고 판단해 주세요.')
    return ' '.join(p for p in parts if p)


def run_call(token, args, question, items, snapshot, selected_id):
    """호출 하나를 실행해 (answer, intent, records, total, action)을 돌려준다."""
    if token == '<maum_0>':
        if args['info'] == '3':
            if not snapshot:
                return '지금 연결돼 분석 중인 카메라가 없습니다. 실시간 관제를 먼저 시작해 주세요.', 'connection', [], None, None
            age = (datetime.now(timezone.utc) - datetime.fromisoformat(snapshot['captured_at'])).total_seconds()
            return f"{snapshot['config']['location']} 카메라가 연결돼 있고 마지막 화면은 {max(0, age):.0f}초 전입니다.", 'connection', [], None, None
        intent = 'people' if args['info'] in ('1', '4') else 'scene'
        res = answer_query(question, items, snapshot, intent)
        loc = args['location']
        if snapshot and loc != '-1' and loc.replace(' ', '') not in snapshot['config']['location'].replace(' ', ''):
            res['answer'] = f"{loc} 카메라는 지금 분석 중이 아닙니다. 현재 분석 중인 화면 기준으로 답합니다. " + res['answer']
        return res['answer'], intent, res.get('records', []), None, None
    if token == '<maum_1>':
        rows = find_records(items, args['event_type'], args['time_range'], args['review_status'], args['location'])
        router.last_list = [i['id'] for i in rows[:5]]
        when = {'1': '최근 ', '2': '오늘 ', '3': '어제 ', '4': '지난 한 시간 동안의 ', '5': '이번 주 '}.get(args['time_range'], '')
        where = '' if args['location'] == '-1' else args['location'] + '의 '
        state = {'1': '검토 전 ', '2': '조치 완료된 '}.get(args['review_status'], '')
        what = {'1': '낙상 후보', '2': '장기 체류 후보', '3': '구역 감지 기록'}.get(args['event_type'], '감지 기록')
        topic = f'{when}{where}{state}{what}'
        if not rows:
            answer = f"{josa(topic, '은', '는')} 없습니다."
            if args['event_type'] in ('1', '2'): answer += ' 감지되지 않았거나 분석하지 않은 시간은 포함하지 않습니다.'
            return answer, 'records', [], 0, None
        answer = f"{josa(topic, '은', '는')} {len(rows)}건입니다. 가장 최근은 {describe(rows[0])}입니다. 관련 장면을 화면에서 확인해 주세요."
        return answer, 'records', [compact_record(i) for i in rows[:5]], len(rows), None
    if token in ('<maum_2>', '<maum_3>', '<maum_6>'):
        item, ask = resolve(args['event_ref'], items, selected_id)
        if not item:
            return ask, 'clarify', [], None, None
        rec = [compact_record(item)]
        if token == '<maum_2>':
            return f'{describe(item)} 근거 장면을 엽니다.', 'evidence', rec, None, {'type': 'open_record', 'record_id': item['id']}
        if token == '<maum_3>':
            return reason_text(item), 'reason', rec, None, {'type': 'open_record', 'record_id': item['id']}
        if args['status'] == '-1':
            return f"{josa(describe(item), '을', '를')} 미확인, 확인 중, 처리 완료 중 어떤 상태로 바꿀까요?", 'clarify', rec, None, None
        status = STATUS[args['status']]
        if item['status'] == status:
            return f"{josa(describe(item), '은', '는')} 이미 {STATUS_LABEL[status]} 상태입니다.", 'status', rec, None, None
        # 음성 오인식으로 기록이 바뀌지 않도록 바로 저장하지 않고 앱에서 확인을 받는다.
        return (f"{josa(describe(item), '을', '를')} {STATUS_LABEL[item['status']]}에서 {josa(STATUS_LABEL[status], '으로', '로')} 바꿀까요? 확인을 누르면 저장합니다.",
                'status', rec, None, {'type': 'confirm_status', 'record_id': item['id'], 'status': status})
    if token == '<maum_4>':
        return answer_query(question, items, snapshot, 'help')['answer'] + ' 이 알림 왜 떴어, 첫 번째 기록 처리 완료로 바꿔 줘 처럼 말할 수도 있어요.', 'help', [], None, None
    return REJECT[args['reason']], 'reject', [], None, None


def answer_with_llm(question, items, snapshot=None, selected_id=None):
    """학습한 모델로 답한다. 쓸 수 없으면 None(→ 규칙 처리)."""
    if not question or not router.available():
        return None
    start = time.perf_counter()
    raw = router.generate(question)
    if not raw or spec.validate(raw):
        return None
    calls = [spec.parse(c) for c in spec.split_calls(raw)]
    parts = [run_call(t, a, question, items, snapshot, selected_id) for t, a in calls]
    records, seen = [], set()
    for p in parts:
        for r in p[2]:
            if r['id'] not in seen: seen.add(r['id']); records.append(r)
    totals = [p[3] for p in parts if p[3] is not None]
    return {'question': question, 'intent': '+'.join(p[1] for p in parts), 'answer': ' '.join(p[0] for p in parts),
            'records': records, 'total': totals[0] if len(totals) == 1 else (sum(totals) if totals else None),
            'actions': [a for i, a in enumerate(p[4] for p in parts) if a and a not in [p[4] for p in parts][:i]], 'generated': False, 'engine': 'llm', 'function_call': raw,
            'latency_ms': round((time.perf_counter() - start) * 1000), 'basis': '학습한 sLLM이 기능 호출을 고르고, 실제 관제 상태·저장 기록으로 답함'}
