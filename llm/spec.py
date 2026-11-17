"""Sightline 음성 조회용 기능 호출(Function Call) 명세.

사용자 발화 한 문장을 `<maum_N>(인자=값, ...)<maum_end>` 한 줄로 바꾸는 싱글턴 형식이다.
마음AI 특강2의 기능 토큰 방식과 같다. 정수 인자에서 -1은 '발화에 언급 없음'이다.
문자열 인자(location)는 발화에 나온 장소 표현을 그대로 옮기고, 없으면 -1이다.
"""

FUNCTIONS = [
    {
        'token': '<maum_0>', 'name': 'get_live_status', 'label': '실시간 상태',
        'summary': '지금 카메라 화면의 사람 수, 상황 요약, 연결 상태, 지정 구역 안 사람 여부를 조회한다',
        'args': {
            'location': '장소 이름(발화 그대로). 없으면 -1 = 현재 선택한 카메라',
            'info': '1 사람 수 · 2 상황 요약 · 3 카메라 연결 상태 · 4 지정 구역 안 사람 여부 · -1 언급 없음(상황 요약으로 처리)',
        },
        'app': "POST /api/assistant/query  intent=people(info=1,4) / scene(info=2,-1) · 연결 상태(info=3)는 /api/live/sessions",
    },
    {
        'token': '<maum_1>', 'name': 'list_risk_candidates', 'label': '감지 기록 조회',
        'summary': '저장된 사건 후보 기록을 종류, 기간, 검토 상태, 장소로 찾고 건수를 센다',
        'args': {
            'event_type': '1 낙상 후보 · 2 장기 체류 후보 · 3 구역 내 사람 감지 · -1 전체',
            'time_range': '1 최근(아까·방금) · 2 오늘 · 3 어제 · 4 지난 한 시간 · 5 이번 주 · -1 언급 없음',
            'review_status': '1 검토 전(미처리) · 2 조치 완료 · -1 전체',
            'location': '장소 이름(발화 그대로) · -1 전체',
        },
        'app': 'POST /api/assistant/query  intent=fall/presence/pending/today/recent + location',
    },
    {
        'token': '<maum_2>', 'name': 'open_event_evidence', 'label': '근거 장면 열기',
        'summary': '사건 후보의 전후 근거 장면(직전 자세, 자세 전환, 발생 시점)을 화면에 연다',
        'args': {'event_ref': '1 지금 선택한(이·그) 기록 · 2 가장 최근 기록 · 3 목록 첫 번째 · 4 두 번째 · 5 세 번째'},
        'app': '감지 상세 화면(UI-08) 열기. event_ref=1인데 선택한 기록이 없으면 앱이 되묻는다',
    },
    {
        'token': '<maum_3>', 'name': 'get_event_reason', 'label': '판단 근거 설명',
        'summary': '사건 후보로 분류된 규칙과 관찰 신호, 불확실성 안내를 읽어 준다',
        'args': {'event_ref': '1 지금 선택한(이·그) 기록 · 2 가장 최근 기록 · 3 목록 첫 번째 · 4 두 번째 · 5 세 번째'},
        'app': '기록의 analysis.rule / 관찰 신호 요약. 선택 기록이 없으면 앱이 되묻는다',
    },
    {
        'token': '<maum_4>', 'name': 'show_help', 'label': '사용 안내',
        'summary': '음성으로 물어볼 수 있는 항목과 예시 질문을 안내한다',
        'args': {},
        'app': 'POST /api/assistant/query  intent=help',
    },
    {
        'token': '<maum_5>', 'name': 'reject_request', 'label': '거절·재질문',
        'summary': '지원하지 않거나 하면 안 되는 요청을 기능 호출 없이 안내로 돌린다',
        'args': {'reason': '1 서비스 범위 밖(잡담·날씨 등) · 2 신원·얼굴 식별 요청 · 3 사고 확정·자동 신고 요청 · 4 삭제·메모·설정 변경·여러 건 일괄 변경 요청 · 5 뜻을 알 수 없는 발화'},
        'app': '사유별 고정 안내 문장. 신고·확정은 사람 확인을 안내하고, 기록 변경은 화면에서 하도록 안내',
    },
    {
        'token': '<maum_6>', 'name': 'update_event_status', 'label': '조치 상태 변경',
        'summary': '기록 한 건의 조치 상태를 미확인, 확인 중, 처리 완료 중 하나로 바꾼다',
        'args': {
            'event_ref': '1 지금 선택한(이·그) 기록 · 2 가장 최근 기록 · 3 목록 첫 번째 · 4 두 번째 · 5 세 번째',
            'status': '1 미확인으로 되돌리기 · 2 확인 중 · 3 처리 완료 · -1 언급 없음(앱이 되묻는다)',
        },
        'app': 'PATCH 기록 status = unreviewed / attention / resolved. 저장 전에 앱이 한 번 확인을 받는다. 여러 건 일괄 변경·삭제·메모는 reason=4',
    },
]

TOKENS = [f['token'] for f in FUNCTIONS]
END = '<maum_end>'
ARG_ORDER = {
    '<maum_0>': ['location', 'info'],
    '<maum_1>': ['event_type', 'time_range', 'review_status', 'location'],
    '<maum_2>': ['event_ref'],
    '<maum_3>': ['event_ref'],
    '<maum_4>': [],
    '<maum_5>': ['reason'],
    '<maum_6>': ['event_ref', 'status'],
}
INT_RANGES = {
    'info': {-1, 1, 2, 3, 4},
    'event_type': {-1, 1, 2, 3},
    'time_range': {-1, 1, 2, 3, 4, 5},
    'review_status': {-1, 1, 2},
    'event_ref': {1, 2, 3, 4, 5},
    'reason': {1, 2, 3, 4, 5},
    'status': {-1, 1, 2, 3},
}

SYSTEM_PROMPT = (
    '너는 시설 관제 앱 Sightline의 음성 명령 해석기다. 관리자의 한국어 발화를 기능 호출 한 줄로 바꾼다.\n'
    '<maum_0> 실시간 상태(location, info) <maum_1> 감지 기록 조회(event_type, time_range, review_status, location) '
    '<maum_2> 근거 장면 열기(event_ref) <maum_3> 판단 근거 설명(event_ref) <maum_4> 사용 안내() <maum_5> 거절·재질문(reason)'
)
BASE_EXAMPLES = (
    '\n예시) 지금 일층 복도에 사람 몇 명이야 -> <maum_0>(location=일층 복도, info=1)<maum_end>'
    '\n예시) 오늘 검토 안 한 낙상 후보 보여줘 -> <maum_1>(event_type=1, time_range=2, review_status=1, location=-1)<maum_end>'
    '\n예시) 이 알림 왜 떴어 -> <maum_3>(event_ref=1)<maum_end>')


def render(token, **args):
    """정해진 인자 순서로 출력 문자열을 만든다."""
    order = ARG_ORDER[token]
    assert set(args) == set(order), (token, args)
    body = ', '.join(f'{k}={args[k]}' for k in order)
    return f'{token}({body}){END}'


def parse(text):
    """모델 출력 문자열을 (token, {arg: value}) 로 바꾼다. 형식이 틀리면 None."""
    import re
    m = re.fullmatch(r'\s*(<maum_\d>)\((.*)\)<maum_end>\s*', text)
    if not m or m.group(1) not in ARG_ORDER:
        return None
    token, body = m.groups()
    args = {}
    if body.strip():
        for part in body.split(', '):
            if '=' not in part:
                return None
            k, v = part.split('=', 1)
            args[k.strip()] = v.strip()
    if list(args) != ARG_ORDER[token]:
        return None
    return token, args


def split_calls(text):
    """Parallel 출력(호출 여러 개를 이어 붙인 것)을 호출 하나씩으로 나눈다."""
    import re
    return re.findall(r'<maum_\d>\(.*?\)<maum_end>', text) if text.replace(' ', '') else []


def fn_key(text):
    """집계용 기능 이름: 호출이 2개 이상이면 'Parallel', 아니면 토큰."""
    calls = split_calls(text)
    return 'Parallel' if len(calls) > 1 else text[:8]


def validate(text):
    """출력이 명세에 맞으면 빈 목록, 아니면 문제 목록. Parallel(호출 2개 이상)도 받는다."""
    calls = split_calls(text)
    if len(calls) > 1 and ''.join(calls) == text.strip():
        return [p for c in calls for p in validate(c)]
    parsed = parse(text)
    if not parsed:
        return ['형식 오류']
    token, args = parsed
    problems = []
    for k, v in args.items():
        if k == 'location':
            if v != '-1' and not v:
                problems.append('location 빈 값')
        elif int(v) not in INT_RANGES[k]:
            problems.append(f'{k}={v} 범위 밖')
    return problems
