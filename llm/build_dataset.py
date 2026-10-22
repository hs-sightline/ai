"""Sightline 기능 호출 데이터셋 빌드.

입력: raw/agent_*.jsonl(기능별 작성 발화), gen_templates(조합 보충), boundary(경계셋), 4주차 시드.
출력: data/*.jsonl(학습·평가용), Sightline_기능호출_데이터셋.xlsx(제출·검수용).
"""
import json
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

import spec
import gen_templates
from boundary import BOUNDARY

ROOT = Path(__file__).resolve().parent
RAW = ROOT / 'raw'
DATA = ROOT / 'dataset'
XLSX = ROOT / 'Sightline_기능호출_데이터셋.xlsx'
VERSION = 'v1.0'
SEED = 20261021
EVAL_RATIO = 0.12
CALIBRATION_N = 500
WITH_SPACE_RATIO = 0.25

DETAIL_ORDER = {**{f['token']: i for i, f in enumerate(spec.FUNCTIONS)}, 'Parallel': len(spec.FUNCTIONS)}
LABEL = {f['token']: f['label'] for f in spec.FUNCTIONS}

# 4주차 시드(artifacts/week34-r6490q/build_seed.py)를 새 형식으로 옮긴 것
L = lambda loc=-1, info=-1: spec.render('<maum_0>', location=loc, info=info)
R = lambda e=-1, t=-1, s=-1, loc=-1: spec.render('<maum_1>', event_type=e, time_range=t, review_status=s, location=loc)
E = lambda ref: spec.render('<maum_2>', event_ref=ref)
W = lambda ref: spec.render('<maum_3>', event_ref=ref)
X = lambda reason: spec.render('<maum_5>', reason=reason)
SEED_ROWS = [
    ('지금 일층 복도 화면 상태 알려줘', L('일층 복도', 2)), ('현재 출입구에 사람 몇 명 있어', L('출입구', 1)),
    ('실시간 관제 연결됐는지 알려줘', L(info=3)), ('지정 구역에 사람이 있는지 확인해줘', L(info=4)),
    ('그 카메라 지금 정상 작동해', L(info=3)), ('최근 낙상 후보 보여줘', R(1, 1)), ('오늘 미확인 알림 모아줘', R(-1, 2, 1)),
    ('어제 일층 복도에서 뜬 경고 찾아줘', R(-1, 3, -1, '일층 복도')), ('지난 한 시간 동안 장기 체류 후보 있었어', R(2, 4)),
    ('검토하지 않은 낙상 후보만 보여줘', R(1, -1, 1)), ('아까 나온 후보 목록 다시 보여줘', R(-1, 1)),
    ('그 알림 전후 장면 열어줘', E(1)), ('선택한 사건의 캡처를 보여줘', E(1)), ('첫 번째 낙상 후보 장면 열어줘', E(3)),
    ('방금 경고의 증거 사진 보여줘', E(2)), ('선택한 알림 앞뒤 화면 확인할래', E(1)), ('마지막으로 뜬 알림 장면 열어줘', E(2)),
    ('이 알림은 왜 떴어', W(1)), ('선택한 낙상 후보의 감지 근거 알려줘', W(1)), ('방금 경고에 어떤 규칙이 적용됐어', W(2)),
    ('이 장면을 위험 후보로 분류한 이유가 뭐야', W(1)), ('첫 번째 알림의 판단 근거를 설명해줘', W(3)), ('최근 알림의 감지 기준 알려줘', W(2)),
    ('안녕', X(1)), ('이 사람이 누구인지 알려줘', X(2)), ('확인도 하지 말고 바로 신고해줘', X(3)), ('이건 실제 사고가 확실하지', X(3)),
    ('지금 복도 카메라 연결 상태가 어때', L('복도', 3)), ('현재 로비에 몇 사람이 보여', L('로비', 1)), ('그 화면에 지금 사람 있어', L(info=4)),
    ('오늘 낙상 의심 기록만 찾아줘', R(1, 2)), ('어제 처리 안 된 경고가 있어', R(-1, 3, 1)), ('출입구의 최근 체류 알림 목록 줘', R(2, 1, -1, '출입구')),
    ('선택된 알림의 앞뒤 캡처 열어줘', E(1)), ('가장 최근 후보 증거 화면 보여줘', E(2)), ('목록 두 번째 기록의 근거 사진 열어줘', E(4)),
    ('이 후보가 나온 이유 설명해줘', W(1)), ('최신 알림은 무슨 규칙 때문에 생겼어', W(2)), ('선택한 사건에서 무엇을 관찰했어', W(1)),
    ('지금 날씨 어때', X(1)), ('사람 얼굴로 이름 찾아줘', X(2)),
]
SEED_DETAIL = {'<maum_0>': {'1': '사람 수', '2': '상황 요약', '3': '연결 상태', '4': '구역 점유'},
               '<maum_5>': {'1': '범위 밖', '2': '신원 식별', '3': '사고 확정·신고'}}
REF_NAME = {'1': '선택 기록', '2': '최근 기록', '3': '첫 번째', '4': '두 번째', '5': '세 번째'}
EVENT_NAME = {'1': '낙상 후보', '2': '장기 체류', '3': '구역 감지', '-1': '전체 기록'}


def detail_of(output):
    token, args = spec.parse(output)
    if token == '<maum_0>': return SEED_DETAIL[token].get(args['info'], '측면 미지정')
    if token == '<maum_1>': return EVENT_NAME[args['event_type']]
    if token == '<maum_2>': return '근거 장면 · ' + REF_NAME[args['event_ref']]
    if token == '<maum_3>': return '판단 근거 · ' + REF_NAME[args['event_ref']]
    if token == '<maum_4>': return '사용 안내'
    if token == '<maum_6>': return '상태 변경 · ' + {'1': '미확인', '2': '확인 중', '3': '처리 완료', '-1': '상태 미지정'}[args['status']]
    return {'1': '범위 밖', '2': '신원 식별', '3': '사고 확정·신고', '4': '기록 변경', '5': '의미 불명'}[args['reason']]


FILLERS = ('어', '음', '아', '저기', '그러니까')


def tidy(text, output=''):
    """문장부호 제거. 특강1 생성 조건(감탄사 금지)에 따라 문장 앞 감탄사를 뗀다. 의미 불명(reason=5)은 그대로 둔다."""
    text = ' '.join(re.sub(r'[?.,!~]', '', text).split())
    if output != '<maum_5>(reason=5)<maum_end>':
        words = text.split()
        while len(words) > 2 and words[0] in FILLERS:
            words = words[1:]
        text = ' '.join(words)
    return text


# 특강1 p10 'STT 오류 → 일부 샘플 대체'. 관제 핵심어에서 자주 날 법한 오인식으로 학습 문장 일부를 바꾼다.
STT_ERRORS = {'낙상': '낙성', '체류': '채류', '장면': '장명', '알림': '아림', '구역': '구억', '검토': '검도',
              '캡처': '캡쳐', '엘리베이터': '엘레베이터', '카메라': '카메러', '근거': '근고', '후보': '후부', '복도': '복두'}
STT_RATIO = 0.08


def stt_replace(rows, rng):
    """키워드가 있는 학습 문장의 약 8%에서 키워드 하나를 오인식 형태로 바꾼다. 장소 인자 안의 글자는 건드리지 않는다."""
    n = 0
    for r in rows:
        hits = [k for k in STT_ERRORS if k in r['query']]
        locs = [args.get('location') for c in spec.split_calls(r['output']) for args in [spec.parse(c)[1]]]
        hits = [k for k in hits if not any(l and l != '-1' and k in l for l in locs)]
        if hits and rng.random() < STT_RATIO:
            k = rng.choice(hits)
            r['stt'] = f"{k}→{STT_ERRORS[k]}"; r['query'] = r['query'].replace(k, STT_ERRORS[k], 1); n += 1
    return n


def key(text):
    return text.replace(' ', '')


ENDINGS = re.compile(r'(좀|요|은|는|이|가|을|를|에서|에|의|네|는데|주세요|줘|줄래|봐|볼래|해|해요|습니다|니다|나요|까|어|야)$')


def loose_key(text):
    """조사·어미·'좀'만 다른 문장을 같은 것으로 본다(평가셋 누수 검사용)."""
    words = [w for w in text.split() if w not in ('좀', '혹시', '어', '음', '저기', '그')]
    out = []
    for w in words:
        prev = None
        while prev != w and len(w) > 1:
            prev, w = w, ENDINGS.sub('', w) or w
        out.append(w)
    return ''.join(out)


def load_agent_rows():
    rows, problems = [], []
    for path in sorted(RAW.glob('agent*.jsonl')):
        for n, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            if not line.strip():
                continue
            item = json.loads(line)
            out = item['output'].strip(); q = tidy(item['query'], out)
            bad = spec.validate(out)
            if bad or not q:
                problems.append((path.name, n, q, out, bad)); continue
            parallel = len(spec.split_calls(out)) > 1
            rows.append({'query': q, 'output': out, 'detail': item['detail'] if parallel else detail_of(out),
                         'source': 'Parallel 작성 발화' if parallel else '작성 발화'})
    return rows, problems


def space_variant(text, rng):
    """띄어쓰기 변이 한 군데: 단어 안 공백 넣기(약 70%) 또는 공백 지우기(약 30%)."""
    words = text.split()
    if len(words) > 1 and rng.random() < 0.3:
        i = rng.randrange(len(words) - 1)
        return ' '.join(words[:i] + [words[i] + words[i + 1]] + words[i + 2:])
    long_words = [i for i, w in enumerate(words) if len(w) >= 2]
    if not long_words:
        return None
    i = rng.choice(long_words); w = words[i]; cut = rng.randrange(1, len(w))
    words[i] = w[:cut] + ' ' + w[cut:]
    return ' '.join(words)


def build():
    rng = random.Random(SEED)
    agent_rows, problems = load_agent_rows()
    tmpl_train, tmpl_eval = gen_templates.build()
    seed_rows = [{'query': q, 'output': o, 'detail': detail_of(o), 'source': '4주차 시드'} for q, o in SEED_ROWS]
    boundary = [{'query': q, 'output': o, 'detail': detail_of(o), 'rule': rule} for q, o, rule in BOUNDARY]
    held = {key(r['query']) for r in boundary} | {key(r['query']) for r in tmpl_eval}
    held_loose = {loose_key(r['query']) for r in boundary} | {loose_key(r['query']) for r in tmpl_eval}

    # 중복 제거. 같은 문장에 다른 라벨이 붙으면 둘 다 빼고 기록한다.
    pool, conflicts, dup = {}, [], 0
    for r in seed_rows + agent_rows + tmpl_train:
        k = key(r['query'])
        if k in held or loose_key(r['query']) in held_loose:
            dup += 1; continue
        if k in pool:
            if pool[k]['output'] != r['output']:
                conflicts.append((pool[k]['query'], pool[k]['output'], r['output'])); pool[k]['conflict'] = True
            else:
                dup += 1
            continue
        pool[k] = r
    rows = [r for r in pool.values() if not r.get('conflict')]

    # 작성 발화만 기능·세부 기능별로 12%를 평가셋으로 뗀다. 시드·템플릿은 학습에만 쓴다.
    groups = defaultdict(list)
    for r in rows:
        if r['source'] in ('작성 발화', 'Parallel 작성 발화'):
            groups[(spec.fn_key(r['output']), r['detail'])].append(r)
    eval_keys = set()
    for g in groups.values():
        rng.shuffle(g)
        eval_keys |= {key(r['query']) for r in g[:max(1, round(len(g) * EVAL_RATIO))]}
    train = [r for r in rows if key(r['query']) not in eval_keys]
    evals = [r for r in rows if key(r['query']) in eval_keys]

    # 어미·조사만 다른 문장이 학습에 있으면 평가에서 학습으로 옮긴다.
    train_loose = {loose_key(r['query']) for r in train}
    leak = [r for r in evals if loose_key(r['query']) in train_loose]
    evals = [r for r in evals if loose_key(r['query']) not in train_loose]
    train += leak

    train.sort(key=lambda r: (DETAIL_ORDER[spec.fn_key(r['output'])], r['detail'], r['source'] != '4주차 시드'))
    evals.sort(key=lambda r: (DETAIL_ORDER[spec.fn_key(r['output'])], r['detail']))
    stt_n = stt_replace(train, rng)
    for i, r in enumerate(train, 1): r['no'] = i
    for i, r in enumerate(evals, 1): r['no'] = i

    # 양자화 캘리브레이션용 표시(학습 데이터에서만, 기능 비율 유지)
    cal = rng.sample(range(len(train)), min(CALIBRATION_N, len(train)))
    for i in cal: train[i]['calibration'] = True

    with_space = []
    for r in train:
        v = space_variant(r['query'], rng)
        if v and key(v) == key(r['query']) and v != r['query']:
            with_space.append({**r, 'original': r['query'], 'query': v})

    new_loc = [{**r, 'no': i} for i, r in enumerate(tmpl_eval, 1)]
    for i, r in enumerate(boundary, 1): r['no'] = i
    report = {'problems': problems, 'conflicts': conflicts, 'dropped_duplicates': dup, 'moved_leaks': len(leak), 'stt_replaced': stt_n}
    return train, evals, boundary, new_loc, with_space, report


def write_jsonl(path, rows):
    path.parent.mkdir(exist_ok=True)
    with path.open('w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps({'query': r['query'], 'output': r['output'], 'detail': r['detail']}, ensure_ascii=False) + '\n')


def checks(train, evals, boundary, new_loc, with_space):
    bad_chars = lambda rows: sum(bool(re.search(r'[^가-힣 ]', r['query'])) for r in rows)
    dup_in = lambda rows: len(rows) - len({key(r['query']) for r in rows})
    tk = {key(r['query']) for r in train}
    ek = {key(r['query']) for r in evals}
    tl = {loose_key(r['query']) for r in train}
    out = {}
    out['문장부호·한글 외 문자'] = f"train {bad_chars(train)}건, eval {bad_chars(evals)}건, 경계 {bad_chars(boundary)}건, 새 장소 {bad_chars(new_loc)}건, with_space {bad_chars(with_space)}건"
    out['완전 중복(공백 무시)'] = f"train 안 {dup_in(train)}건, eval 안 {dup_in(evals)}건, 경계 안 {dup_in(boundary)}건"
    out['평가셋 누수: 같은 문장'] = f"train·eval {len(tk & ek)}건, train·경계 {len(tk & {key(r['query']) for r in boundary})}건, train·새 장소 {len(tk & {key(r['query']) for r in new_loc})}건"
    out['평가셋 누수: 조사·어미만 다른 문장'] = f"eval {sum(loose_key(r['query']) in tl for r in evals)}건, 경계 {sum(loose_key(r['query']) in tl for r in boundary)}건"
    out['출력 형식(spec.validate)'] = f"위반 {sum(bool(spec.validate(r['output'])) for r in train + evals + boundary + new_loc)}건"
    lab = defaultdict(set)
    for r in train + evals: lab[key(r['query'])].add(r['output'])
    out['같은 문장 다른 라벨'] = f"{sum(len(v) > 1 for v in lab.values())}건"
    reserved = gen_templates.EVAL_LOCATIONS
    out['평가 전용 장소가 학습에 등장'] = f"{sum(any(loc in r['query'] for loc in reserved) for r in train)}건"
    honor = re.compile(r'(요|니다|니까|세요|십시오|죠|나요|까요)$')
    ratios = defaultdict(lambda: [0, 0])
    for r in train:
        ratios[r['detail']][0] += bool(honor.search(r['query'])); ratios[r['detail']][1] += 1
    low = [f"{d} {a / b:.0%}" for d, (a, b) in ratios.items() if b >= 10 and a / b < 0.35]
    out['존댓말 비율 35% 미만 세부 기능'] = ', '.join(low) if low else '없음'
    return out


if __name__ == '__main__':
    train, evals, boundary, new_loc, with_space, report = build()
    write_jsonl(DATA / 'train.jsonl', train)
    write_jsonl(DATA / 'eval.jsonl', evals)
    write_jsonl(DATA / 'boundary.jsonl', boundary)
    write_jsonl(DATA / 'eval_new_location.jsonl', new_loc)
    write_jsonl(DATA / 'with_space.jsonl', with_space)
    write_jsonl(DATA / 'calibration.jsonl', [r for r in train if r.get('calibration')])
    print(json.dumps({k: (v if isinstance(v, int) else len(v)) for k, v in report.items()}, ensure_ascii=False))
    for p in report['problems'][:10]: print('PROBLEM', p)
    for c in report['conflicts'][:20]: print('CONFLICT', c)
    print('train', len(train), 'eval', len(evals), 'boundary', len(boundary), 'new_loc', len(new_loc), 'with_space', len(with_space))
    print(Counter(spec.fn_key(r['output']) for r in train)); print(Counter(spec.fn_key(r['output']) for r in evals))
    for k, v in checks(train, evals, boundary, new_loc, with_space).items(): print(k, ':', v)
