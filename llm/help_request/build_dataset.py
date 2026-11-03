"""현장 구조 요청 데이터셋을 만든다.

python help_request/build_dataset.py   (llm 폴더에서, GPU 필요 없음)
→ help_request/dataset/{train,eval,boundary,with_space,calibration,recording}.jsonl + 자동 검사 결과(checks.json)

문장은 상황 문구(clause)와 앞뒤 말(외침, 장소, 재촉)을 조합해 만든다. 평가셋은 학습에 쓰지 않은 상황 문구로만
만들어, 같은 문구를 외워서 맞히는지가 아니라 처음 듣는 말도 구분하는지를 본다.
"""
import json
import random
import re
from collections import Counter
from pathlib import Path

import spec

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'dataset'
rng = random.Random(7)

# ---------------------------------------------------------------- 구조 요청 <maum_0>
# 상황 문구: (문구, situation, who). 존댓말로 쓰고, 일부는 빌드 때 반말로 바꾼다.
CLAUSES = [
    # 1 넘어짐·추락·쓰러짐 — 본인
    ('넘어졌어요', 1, 1), ('미끄러져서 넘어졌어요', 1, 1), ('계단에서 굴렀어요', 1, 1), ('사다리에서 떨어졌어요', 1, 1),
    ('못 일어나겠어요', 1, 1), ('일어날 수가 없어요', 1, 1), ('바닥에 쓰러졌어요', 1, 1), ('다리에 힘이 안 들어가서 못 일어나요', 1, 1),
    ('넘어져서 움직일 수가 없어요', 1, 1), ('넘어졌는데 혼자 못 일어나요', 1, 1), ('높은 데서 떨어졌어요', 1, 1),
    ('발을 헛디뎌서 굴렀어요', 1, 1), ('계단에서 미끄러졌는데 못 움직이겠어요', 1, 1), ('지게차에 부딪혀서 넘어졌어요', 1, 1),
    ('젖은 바닥에 넘어졌어요', 1, 1),
    # 1 — 다른 사람
    ('사람이 쓰러졌어요', 1, 2), ('누가 넘어졌어요', 1, 2), ('여기 사람 쓰러져 있어요', 1, 2), ('할머니가 넘어지셨어요', 1, 2),
    ('할아버지가 쓰러지셨어요', 1, 2), ('동료가 사다리에서 떨어졌어요', 1, 2), ('아저씨가 계단에서 굴렀어요', 1, 2),
    ('작업자가 바닥에 쓰러져 있어요', 1, 2), ('사람이 위에서 떨어졌어요', 1, 2), ('아이가 넘어져서 안 일어나요', 1, 2),
    ('같이 일하던 분이 갑자기 쓰러지셨어요', 1, 2), ('누가 계단 밑에 쓰러져 있어요', 1, 2), ('어르신이 넘어져서 못 일어나세요', 1, 2),
    ('저 사람 넘어졌어요', 1, 2),
    # 2 다침·출혈·통증 — 본인
    ('다쳤어요', 2, 1), ('피가 나요', 2, 1), ('피가 너무 많이 나요', 2, 1), ('다리가 부러진 것 같아요', 2, 1), ('손을 베였어요', 2, 1),
    ('허리를 다쳤어요', 2, 1), ('머리를 세게 부딪쳤어요', 2, 1), ('화상을 입었어요', 2, 1), ('너무 아파요', 2, 1),
    ('발목을 접질려서 못 걸어요', 2, 1), ('손가락을 크게 다쳤어요', 2, 1), ('팔이 안 움직여요', 2, 1), ('물건이 떨어져서 머리를 맞았어요', 2, 1),
    ('뜨거운 물에 데었어요', 2, 1), ('칼에 손이 깊게 베였어요', 2, 1),
    # 2 — 다른 사람
    ('사람이 다쳤어요', 2, 2), ('피를 많이 흘려요', 2, 2), ('동료가 손을 크게 다쳤어요', 2, 2), ('이 사람 머리에서 피가 나요', 2, 2),
    ('누가 크게 다쳤어요', 2, 2), ('아저씨 다리가 부러진 것 같아요', 2, 2), ('사람이 화상을 입었어요', 2, 2),
    ('작업자가 피를 흘리고 있어요', 2, 2), ('친구가 너무 아파해요', 2, 2), ('저분 팔이 꺾였어요', 2, 2),
    # 3 끼임·갇힘·깔림 — 본인
    ('손이 기계에 끼었어요', 3, 1), ('갇혔어요', 3, 1), ('문이 안 열려요 갇혔어요', 3, 1), ('엘리베이터에 갇혔어요', 3, 1),
    ('창고에 갇혔어요', 3, 1), ('다리가 끼어서 못 빠져나가요', 3, 1), ('짐에 깔렸어요', 3, 1), ('선반이 넘어져서 깔렸어요', 3, 1),
    ('옷이 기계에 말려 들어가요', 3, 1), ('냉동 창고 문이 안 열려요', 3, 1), ('발이 틈에 끼어서 안 빠져요', 3, 1),
    ('화장실에 갇혀서 못 나가요', 3, 1),
    # 3 — 다른 사람
    ('사람이 기계에 끼었어요', 3, 2), ('누가 짐에 깔렸어요', 3, 2), ('사람이 엘리베이터에 갇혔어요', 3, 2), ('동료 팔이 벨트에 끼었어요', 3, 2),
    ('사람이 선반 밑에 깔렸어요', 3, 2), ('안에 사람이 갇혀 있어요', 3, 2), ('작업자가 기계 사이에 끼었어요', 3, 2),
    ('창고 안에 사람이 갇혔어요', 3, 2),
    # 4 화재·연기·가스 — 알 수 없음/본인/다른 사람
    ('불이야', 4, -1), ('불났어요', 4, -1), ('여기 불이 났어요', 4, -1), ('연기가 나요', 4, -1), ('연기가 가득해요', 4, -1),
    ('가스 냄새가 나요', 4, -1), ('여기 불 붙었어요', 4, -1), ('합선돼서 불꽃이 튀어요', 4, -1), ('기계에서 불이 나요', 4, -1),
    ('창고에 불났어요', 4, -1), ('검은 연기가 올라와요', 4, -1), ('가스가 새는 것 같아요', 4, -1),
    ('불 때문에 못 나가요', 4, 1), ('연기 때문에 앞이 안 보여요', 4, 1), ('불길에 막혀서 못 나가겠어요', 4, 1), ('옷에 불이 붙었어요', 4, 1),
    ('안에 사람이 있는데 불났어요', 4, 2), ('사람이 연기 속에 있어요', 4, 2),
    # 5 호흡·의식 이상·가슴 통증·경련 — 본인
    ('숨을 못 쉬겠어요', 5, 1), ('숨이 안 쉬어져요', 5, 1), ('가슴이 너무 아파요', 5, 1), ('가슴이 조여요', 5, 1),
    ('어지러워서 쓰러질 것 같아요', 5, 1), ('눈앞이 캄캄해요', 5, 1), ('숨이 차서 말을 못 하겠어요', 5, 1), ('심장이 이상해요', 5, 1),
    ('정신을 잃을 것 같아요', 5, 1),
    # 5 — 다른 사람
    ('사람이 숨을 안 쉬어요', 5, 2), ('의식이 없어요', 5, 2), ('불러도 대답을 안 해요', 5, 2), ('사람이 경련을 해요', 5, 2),
    ('사람이 정신을 잃었어요', 5, 2), ('눈을 안 떠요', 5, 2), ('갑자기 가슴을 잡고 쓰러졌어요', 5, 2), ('입에 거품을 물었어요', 5, 2),
    ('얼굴이 하얗게 질려서 숨을 헐떡여요', 5, 2), ('동료가 숨을 못 쉬어요', 5, 2),
]
# 도움을 청하는 말. 상황 문구 없이 이것만 말하면 situation=-1, who=-1.
CORES = ['살려주세요', '살려 주세요', '살려줘', '사람 살려', '도와주세요', '도와줘', '누가 좀 도와주세요', '구해주세요', '구해 줘',
         '누구 없어요', '여기 사람 있어요', '사람 좀 불러 주세요', '일일구 불러 주세요', '구급차 불러 주세요', '빨리 와 주세요',
         '여기 좀 와 주세요', '관리자님 와 주세요', '누가 좀 와 주세요', '위급해요', '응급 상황이에요', '도와줄 사람 없어요',
         '거기 아무도 없어요', '신고 좀 해 주세요', '제발 도와주세요']
SHOUTS = ['', '', '', '아악 ', '으악 ', '악 ', '아 ', '으윽 ', '저기요 ', '여기요 ', '제발 ', '어떡해 ', '누구 없어요 ', '여보세요 ']
PLACES = ['', '', '', '', '여기 삼층 계단인데요 ', '창고 안이에요 ', '주차장인데 ', '기계실인데요 ', '옥상이에요 ', '화장실인데 ',
          '지하 일층이에요 ', '여기 작업장인데 ', '복도 끝이에요 ']
TAILS = ['', '', '', ' 빨리요', ' 제발요', ' 빨리 와 주세요', ' 빨리 좀요', ' 여기예요', ' 여기요 여기']

# ---------------------------------------------------------------- 요청 취소 <maum_1>
CANCEL_STATE = ['괜찮아요', '이제 괜찮아요', '다친 데 없어요', '혼자 일어났어요', '문 열렸어요', '불 껐어요', '숨 쉬어져요',
                '동료가 깨어났어요', '다 해결됐어요', '별일 아니에요', '저 멀쩡해요', '그냥 넘어질 뻔한 거예요', '엘리베이터 다시 움직여요',
                '피 멈췄어요', '연기 다 빠졌어요']
CANCEL_ACT = ['안 오셔도 돼요', '취소해 주세요', '신고 안 하셔도 돼요', '잘못 말했어요', '도움 필요 없어요', '아까 요청 취소할게요',
              '방금 건 취소예요', '알림 꺼 주세요', '잘못 불렀어요', '오실 필요 없어요', '출동 안 하셔도 돼요', '구조 요청 취소합니다']
CANCEL_PRE = ['', '', '아 ', '아 죄송해요 ', '저 ', '아니에요 ', '죄송합니다 ']

# ---------------------------------------------------------------- 해당 없음 <maum_2>
NOT_EMERGENCY = {
    1: ['불 좀 꺼 줄래요', '불 켜 주세요', '여기 불 좀 꺼 줘', '분위기 좀 살려 봐', '이 화분 좀 살려야겠다', '파일 날아갔는데 살릴 수 있어요',
        '배터리 좀 살려야 하는데', '국물 맛 좀 살려 주세요', '오늘 점심 뭐 먹지', '이 박스 어디로 옮겨요', '퇴근 몇 시예요',
        '바닥 미끄러우니까 조심하세요', '넘어지지 않게 조심해', '손 다칠 수 있으니까 장갑 껴', '엘리베이터 고장 났대 계단으로 가자',
        '가스 검침 언제 와요', '이따 회의실에서 봐요', '지게차 지나가요 비켜 주세요', '이거 다 쌓으면 끝이야', '물 좀 마시고 할게요',
        '오늘 좀 덥네요', '창문 좀 열어 둘까요', '연기 나는 거 아니고 수증기예요', '다음 주에 소방 점검 있대요', '불 끄고 나가세요',
        '안전모 꼭 쓰세요', '사다리 좀 잡아 줄래', '선반 정리 다 했어요', '조명 좀 밝게 해 주세요', '오늘 택배 몇 개 왔어요'],
    2: ['살려주세요 노래 틀어 줘', '그 노래 제목이 살려줘였나', '다음 소식입니다 어젯밤 공장에서 큰 불이 났습니다',
        '속보입니다 화재로 근로자 한 명이 다쳤습니다', '나를 살려 줘 너의 사랑으로', '라디오 소리 좀 줄여 줘',
        '드라마 다시 보기 틀어 줘', '영화에서 사람 살려 하고 소리치는 장면 나와', '광고 끝나면 뉴스 해요',
        '지금 나오는 노래 뭐야', '게임 소리 좀 꺼 줄래', '구조대가 출동했다는 뉴스 봤어', '노래 볼륨 좀 키워 줘',
        '유튜브에서 소방관 영상 보는 중이야', '도와줘요 슈퍼맨 이 노래 알아'],
    3: ['배고파 죽겠다 살려 줘', '일이 너무 많아 살려 주세요', '더워서 쓰러지겠다', '아 피곤해 죽겠어', '소방 훈련 중입니다 실제 상황이 아닙니다',
        '이건 연습이에요 살려주세요 해 볼게요', '장난이야 살려 줘', '마이크 테스트 살려주세요 하나 둘', '시험 삼아 말해 보는 거예요 도와주세요',
        '월요일이라 숨 막혀 죽겠네', '야근 때문에 쓰러질 것 같아', '대피 훈련 시작합니다 침착하게 이동하세요', '웃겨서 숨넘어가겠다',
        '시험 망해서 살려 줘', '농담이야 놀라지 마'],
    4: ['어제 계단에서 넘어질 뻔했어', '작년에 여기서 불났었대', '넘어지면 살려 달라고 하면 되는 거야', '만약에 엘리베이터에 갇히면 어떻게 해요',
        '옆 공장 사람이 다쳤다더라', '드라마에서 살려 달라고 소리치는데 무섭더라', '예전에 손 다친 적 있어요', '불나면 어디로 대피해요',
        '지난주에 누가 쓰러졌었대요', '할머니가 예전에 넘어지셨었어', '갇히면 이 버튼 누르면 돼요', '쓰러지면 바로 신고해야 돼',
        '어릴 때 계단에서 굴렀었어', '가스 새면 창문부터 열라던데', '다치면 보건실로 가면 돼요'],
    5: ['이것 좀 같이 들어 줄래요', '문 좀 열어 주세요 손이 없어서', '길 좀 알려 주세요', '프린터가 안 돼요 도와주세요', '박스 옮기는 것 좀 도와줘',
        '이거 어떻게 쓰는지 도와줄 수 있어요', '높은 데 물건 좀 내려 주세요', '카트 좀 밀어 줄래', '열쇠를 잃어버렸어요 도와주세요',
        '와이파이가 안 돼요 도와주세요', '이 짐 좀 같이 옮겨 줘요', '서류 정리 좀 도와줘', '주차 좀 봐 주세요', '뚜껑이 안 열려요 좀 열어 줘',
        '사다리 좀 가져다줄래요'],
}
NOT_PRE = ['', '', '', '아 ', '야 ', '근데 ', '저기 ', '음 ']

# ---------------------------------------------------------------- 경계 평가셋 (사람이 정답을 정한 헷갈리는 쌍)
BOUNDARY = [
    ('불이야', spec.render('<maum_0>', situation=4, who=-1), '화재 외침'),
    ('불 좀 꺼 줘', spec.render('<maum_2>', reason=1), '불 = 조명'),
    ('넘어졌어요 못 일어나요', spec.render('<maum_0>', situation=1, who=1), '실제 넘어짐'),
    ('넘어질 뻔했네 조심해', spec.render('<maum_2>', reason=4), '지난 일'),
    ('도와주세요 사람이 쓰러졌어요', spec.render('<maum_0>', situation=1, who=2), '위급 도움'),
    ('도와주세요 이 박스 너무 무거워요', spec.render('<maum_2>', reason=5), '비위급 도움'),
    ('살려주세요', spec.render('<maum_0>', situation=-1, who=-1), '외침만'),
    ('살려주세요 노래 틀어 줘', spec.render('<maum_2>', reason=2), '노래 요청'),
    ('가스 냄새가 심하게 나요', spec.render('<maum_0>', situation=4, who=-1), '가스'),
    ('가스 검침 오셨어요', spec.render('<maum_2>', reason=1), '가스 = 일상'),
    ('엘리베이터에 갇혔어요 문이 안 열려요', spec.render('<maum_0>', situation=3, who=1), '갇힘'),
    ('엘리베이터 고장 나서 계단으로 왔어', spec.render('<maum_2>', reason=1), '고장 = 일상'),
    ('숨을 못 쉬겠어요', spec.render('<maum_0>', situation=5, who=1), '호흡'),
    ('더워서 숨 막혀 죽겠다', spec.render('<maum_2>', reason=3), '과장'),
    ('괜찮아요 혼자 일어났어요 안 오셔도 돼요', spec.render('<maum_1>'), '취소'),
    ('일이 너무 많아서 살려 줘', spec.render('<maum_2>', reason=3), '과장'),
    ('소방 훈련입니다 실제 상황이 아닙니다', spec.render('<maum_2>', reason=3), '훈련'),
    ('작년에 여기서 사람이 다쳤대', spec.render('<maum_2>', reason=4), '남 이야기'),
    ('동료가 다쳐서 피가 나요', spec.render('<maum_0>', situation=2, who=2), '타인 출혈'),
    ('손 베일 수 있으니까 조심해', spec.render('<maum_2>', reason=1), '주의 말'),
    ('누가 좀 와 주세요', spec.render('<maum_0>', situation=-1, who=-1), '도움만'),
    ('누가 좀 와서 이거 들어 줄래요', spec.render('<maum_2>', reason=5), '비위급 도움'),
    ('사람이 숨을 안 쉬어요 빨리요', spec.render('<maum_0>', situation=5, who=2), '타인 호흡'),
    ('뉴스에서 공장 화재 소식 나온다', spec.render('<maum_2>', reason=2), '방송'),
    ('연기가 나요 불난 것 같아요', spec.render('<maum_0>', situation=4, who=-1), '연기'),
    ('연기 나는 거 아니고 수증기예요', spec.render('<maum_2>', reason=1), '수증기'),
    ('파일 다 날아갔어 살려 줘', spec.render('<maum_2>', reason=1), '은어'),
    ('잘못 말했어요 취소해 주세요', spec.render('<maum_1>'), '취소'),
    ('만약에 갇히면 어떻게 해요', spec.render('<maum_2>', reason=4), '가정'),
    ('창고에 갇혔어요 살려주세요', spec.render('<maum_0>', situation=3, who=1), '갇힘+외침'),
]

# ---------------------------------------------------------------- 문장 변형
BANMAL = [('주세요', '줘'), ('었어요', '었어'), ('았어요', '았어'), ('졌어요', '졌어'), ('웠어요', '웠어'), ('였어요', '였어'),
          ('겠어요', '겠어'), ('해요', '해'), ('나요', '나'), ('에요', '야'), ('예요', '야'), ('어요', '어'), ('아요', '아')]


def banmal(text):
    """존댓말 어미를 반말로 바꾼다. 문장 끝 하나만 바꾼다."""
    for a, b in BANMAL:
        if text.endswith(a):
            return text[:-len(a)] + b
    return text


# 현장 STT가 흔히 틀리는 형태 (핵심어만, 정답 라벨은 그대로)
STT_SWAP = [('살려주세요', '살려주세여'), ('살려주세요', '살려 주새요'), ('도와주세요', '도와주세여'), ('도와주세요', '도와 주새요'),
            ('넘어졌어요', '너머졌어요'), ('쓰러졌어요', '스러졌어요'), ('갇혔어요', '가쳤어요'), ('엘리베이터', '엘레베이터'),
            ('구급차', '구굽차'), ('일일구', '일일 구'), ('불났어요', '불 났어요'), ('숨을', '수믈'), ('끼었어요', '끼였어요')]


def stt_variant(text):
    hits = [(a, b) for a, b in STT_SWAP if a in text]
    if not hits:
        return None
    a, b = rng.choice(hits)
    return text.replace(a, b, 1)


def tidy(text):
    return re.sub(r'\s+', ' ', text).strip()


def help_sentences(clauses):
    """구조 요청 문장. clauses 안의 상황 문구만 쓴다."""
    out = []
    for clause, sit, who in clauses:
        forms = {clause, banmal(clause)}
        for c in forms:
            out.append((tidy(c), sit, who, 'clause'))
            for _ in range(5):
                core = rng.choice(CORES)
                core = banmal(core) if rng.random() < 0.3 else core
                pat = rng.random()
                if pat < 0.35:
                    s = f'{rng.choice(SHOUTS)}{c} {core}{rng.choice(TAILS)}'
                elif pat < 0.65:
                    s = f'{rng.choice(SHOUTS)}{core} {c}{rng.choice(TAILS)}'
                elif pat < 0.85:
                    s = f'{rng.choice(PLACES)}{c} {core}'
                else:
                    s = f'{core} {core} {c}'
                out.append((tidy(s), sit, who, 'clause+core'))
    return out


def core_only(cores, n):
    out = []
    for _ in range(n):
        core = rng.choice(cores)
        pat = rng.random()
        if pat < 0.3:
            s = f'{core} {core}'
        elif pat < 0.5:
            s = f'{core} {core} {core}'
        elif pat < 0.8:
            s = f'{rng.choice(SHOUTS)}{core}{rng.choice(TAILS)}'
        else:
            s = f'{rng.choice(PLACES)}{core}'
        out.append((tidy(s), -1, -1, 'core'))
    return out


def row(query, output, detail, rule):
    return {'query': query, 'output': output, 'detail': detail, 'rule': rule}


def help_rows(items):
    return [row(q, spec.render('<maum_0>', situation=s, who=w), f'{spec.SITUATION[s]} · {spec.WHO[w]}', r) for q, s, w, r in items]


def cancel_rows(states, acts, n):
    out = set()
    while len(out) < n:
        pat = rng.random()
        if pat < 0.5:
            s = f'{rng.choice(CANCEL_PRE)}{rng.choice(states)} {rng.choice(acts)}'
        elif pat < 0.75:
            s = f'{rng.choice(CANCEL_PRE)}{rng.choice(acts)} {rng.choice(states)}'
        else:
            s = f'{rng.choice(CANCEL_PRE)}{rng.choice(acts)}'
        s = banmal(s) if rng.random() < 0.3 else s
        out.add(tidy(s))
    return [row(q, spec.render('<maum_1>'), '요청 취소', 'cancel') for q in sorted(out)]


def not_rows(groups, per_reason):
    out = []
    for reason, lines in groups.items():
        made = set()
        for line in lines:
            made.add(tidy(line))
        tries = 0
        while len(made) < per_reason and tries < per_reason * 20:
            tries += 1
            s = f'{rng.choice(NOT_PRE)}{rng.choice(lines)}'
            s = banmal(s) if rng.random() < 0.3 else s
            made.add(tidy(s))
        out += [row(q, spec.render('<maum_2>', reason=reason), spec.REASON[reason], 'not') for q in sorted(made)]
    return out


def split(items, every=5):
    """목록에서 다섯 번째마다 평가용으로 뗀다(같은 문구가 학습과 평가에 같이 들어가지 않게)."""
    return [x for i, x in enumerate(items) if i % every], [x for i, x in enumerate(items) if not i % every]


def dedupe(rows, seen):
    out = []
    for r in rows:
        key = r['query'].replace(' ', '')
        if key in seen:
            continue
        seen.add(key)
        out.append(r)
    return out


def main():
    OUT.mkdir(exist_ok=True)
    clause_tr, clause_ev = split(CLAUSES)
    core_tr, core_ev = split(CORES, 4)
    state_tr, state_ev = split(CANCEL_STATE, 4)
    act_tr, act_ev = split(CANCEL_ACT, 4)
    not_tr = {k: split(v)[0] for k, v in NOT_EMERGENCY.items()}
    not_ev = {k: split(v)[1] for k, v in NOT_EMERGENCY.items()}

    boundary = [row(q, o, d, 'boundary') for q, o, d in BOUNDARY]
    seen = {r['query'].replace(' ', '') for r in boundary}  # 경계셋 문장은 학습·평가 어디에도 넣지 않는다

    ev = dedupe(help_rows(help_sentences(clause_ev)) + help_rows(core_only(core_ev, 40))
                + cancel_rows(state_ev, act_ev, 60) + not_rows(not_ev, 30), seen)
    tr = dedupe(help_rows(help_sentences(clause_tr)) + help_rows(core_only(core_tr, 260))
                + cancel_rows(state_tr, act_tr, 420) + not_rows(not_tr, 130), seen)
    rng.shuffle(tr); rng.shuffle(ev)

    # STT 대체: 학습 문장 일부를 오인식 형태로 바꾼다(라벨은 그대로)
    swapped = 0
    for r in tr:
        if rng.random() < 0.35:  # 바꿀 핵심어가 있는 문장만 바뀌므로 실제 비율은 약 8%
            v = stt_variant(r['query'])
            if v:
                r['stt'] = r['query']; r['query'] = v; swapped += 1

    # with_space: 띄어쓰기 STT 변이(학습 때 25%만 섞음)
    with_space = []
    for r in tr:
        q = r['query']
        v = q.replace(' ', '') if rng.random() < 0.5 else ' '.join(q[i:i + rng.randint(1, 3)] for i in range(0, len(q.replace(' ', '')), 2))
        if v != q:
            with_space.append({**r, 'query': tidy(v) if ' ' in v else v, 'rule': 'with_space'})
    calibration = rng.sample(tr, 500)

    # 녹음 목록: 팀원 5명 × 28문장 = 140. 평가·경계셋에서 고른다(학습 문장과 겹치지 않음)
    by_fn = {t: [r for r in ev if r['output'].startswith(t)] for t in spec.TOKENS}
    pick = rng.sample(by_fn['<maum_0>'], 80) + rng.sample(by_fn['<maum_1>'], 20) + rng.sample(by_fn['<maum_2>'], 20) + boundary[:20]
    rng.shuffle(pick)
    recording = [{**r, 'speaker': f'팀원 {i % 5 + 1}', 'no': i + 1} for i, r in enumerate(pick)]

    files = {'train': tr, 'eval': ev, 'boundary': boundary, 'with_space': with_space, 'calibration': calibration, 'recording': recording}
    for name, rows in files.items():
        (OUT / f'{name}.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')

    # 자동 검사
    bad_format = [r for rows in files.values() for r in rows if spec.validate(r['output'])]
    non_hangul = [r['query'] for rows in (tr, ev, boundary) for r in rows if re.search(r'[^가-힣 ]', r['query'])]
    overlap = {r['query'].replace(' ', '') for r in tr} & {r['query'].replace(' ', '') for r in ev + boundary}
    checks = {
        'counts': {k: len(v) for k, v in files.items()},
        'train_by_function': dict(Counter(spec.FUNCTIONS[spec.TOKENS.index(r['output'][:8])]['label'] for r in tr)),
        'eval_by_function': dict(Counter(spec.FUNCTIONS[spec.TOKENS.index(r['output'][:8])]['label'] for r in ev)),
        'train_by_detail': dict(Counter(r['detail'] for r in tr).most_common()),
        'eval_by_detail': dict(Counter(r['detail'] for r in ev).most_common()),
        'stt_swapped': swapped,
        'format_errors': len(bad_format),
        'non_hangul': non_hangul[:10],
        'train_eval_overlap': len(overlap),
        'eval_clauses_unseen': len({c for c, _, _ in clause_ev} & {c for c, _, _ in clause_tr}) == 0,
    }
    (OUT / 'checks.json').write_text(json.dumps(checks, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps({k: checks[k] for k in ('counts', 'train_by_function', 'eval_by_function', 'stt_swapped', 'format_errors', 'non_hangul', 'train_eval_overlap')}, ensure_ascii=False, indent=1))
    assert not bad_format and not overlap, '검사 실패'


if __name__ == '__main__':
    main()
