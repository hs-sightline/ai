"""현장 구조 요청용 기능 호출(Function Call) 명세.

카메라 옆 보드(SUDA)가 현장에서 들은 한국어 발화 한 문장을 `<maum_N>(인자=값, ...)<maum_end>` 한 줄로 바꾼다.
기존 관리자 조회 7개 기능(llm/spec.py)과는 별개의 데이터셋이다. 정수 인자에서 -1은 '발화에 언급 없음'이다.
모델은 구조 요청인지와 상황 종류만 고른다. 장소는 마이크가 달린 카메라 위치로 서버가 채운다.
"""

FUNCTIONS = [
    {
        'token': '<maum_0>', 'name': 'request_help', 'label': '구조 요청',
        'summary': '현장에서 위급 상황을 알리는 말을 듣고 관리자에게 긴급 알림을 보낸다',
        'args': {
            'situation': '1 넘어짐·추락·쓰러짐 · 2 다침·출혈·통증 · 3 끼임·갇힘·깔림 · 4 화재·연기·가스 · 5 호흡·의식 이상·가슴 통증·경련 · -1 언급 없음(“살려주세요”만)',
            'who': '1 말하는 본인 · 2 다른 사람 · -1 알 수 없음',
        },
        'app': '서버가 구조 요청 기록을 만들고 같은 카메라의 낙상 후보와 묶어 관리자 휴대폰에 긴급 알림. 현장에는 “관리자에게 알렸습니다” 안내',
    },
    {
        'token': '<maum_1>', 'name': 'cancel_help', 'label': '요청 취소',
        'summary': '방금 한 구조 요청을 현장에서 취소한다는 말을 관리자에게 전한다',
        'args': {},
        'app': '최근 구조 요청에 “현장 취소 요청” 표시만 붙인다. 알림을 지우지 않고 판단은 관리자가 한다',
    },
    {
        'token': '<maum_2>', 'name': 'not_emergency', 'label': '해당 없음',
        'summary': '위급 상황이 아닌 말이어서 아무것도 하지 않는다',
        'args': {
            'reason': '1 일상·작업 대화(“불 좀 꺼 줘”, “분위기 살려 봐”) · 2 노래·방송·영상 소리와 그 요청 · 3 과장·농담·연습·훈련 · 4 지난 일·가정·남 이야기 · 5 위급하지 않은 도움 요청(“박스 좀 같이 들어 줘”)',
        },
        'app': '기록하지 않는다',
    },
]

TOKENS = [f['token'] for f in FUNCTIONS]
END = '<maum_end>'
ARG_ORDER = {
    '<maum_0>': ['situation', 'who'],
    '<maum_1>': [],
    '<maum_2>': ['reason'],
}
INT_RANGES = {
    'situation': {-1, 1, 2, 3, 4, 5},
    'who': {-1, 1, 2},
    'reason': {1, 2, 3, 4, 5},
}
SITUATION = {1: '넘어짐·쓰러짐', 2: '다침·통증', 3: '끼임·갇힘', 4: '화재·연기·가스', 5: '호흡·의식 이상', -1: '상황 언급 없음'}
WHO = {1: '본인', 2: '다른 사람', -1: '알 수 없음'}
REASON = {1: '일상·작업 대화', 2: '노래·방송·영상', 3: '과장·농담·연습', 4: '지난 일·가정·남 이야기', 5: '위급하지 않은 도움 요청'}

SYSTEM_PROMPT = (
    '너는 시설 현장 마이크에서 들은 한국어 발화가 구조 요청인지 판단해 기능 호출 한 줄로 바꾼다.\n'
    '<maum_0> 구조 요청(situation, who) <maum_1> 요청 취소() <maum_2> 해당 없음(reason)'
)
BASE_EXAMPLES = (
    '\n예시) 살려주세요 -> <maum_0>(situation=-1, who=-1)<maum_end>'
    '\n예시) 사람이 쓰러졌어요 도와주세요 -> <maum_0>(situation=1, who=2)<maum_end>'
    '\n예시) 괜찮아요 안 오셔도 돼요 -> <maum_1>()<maum_end>'
    '\n예시) 불 좀 꺼 줘 -> <maum_2>(reason=1)<maum_end>')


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
    import re
    return re.findall(r'<maum_\d>\(.*?\)<maum_end>', text) if text.replace(' ', '') else []


def fn_key(text):
    return text[:8]


def validate(text):
    """출력이 명세에 맞으면 빈 목록, 아니면 문제 목록."""
    parsed = parse(text)
    if not parsed:
        return ['형식 오류']
    token, args = parsed
    return [f'{k}={v} 범위 밖' for k, v in args.items() if int(v) not in INT_RANGES[k]]
