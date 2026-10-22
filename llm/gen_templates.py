"""장소·기간·검토 상태 조합을 빠짐없이 덮는 템플릿 발화.

에이전트가 쓴 자연 발화(raw/agent_*.jsonl)만으로는 인자 조합이 고르지 않아서 보충한다.
학습용은 TRAIN_LOCATIONS, 평가용은 EVAL_LOCATIONS(학습에 없는 장소)만 쓴다.
"""
import random
from spec import render

TRAIN_LOCATIONS = [
    '일층 복도', '이층 복도', '삼층 병동', '출입구', '로비', '주차장', '지하 일층 주차장', '엘리베이터 앞',
    '계단', '이층 휴게실', '후문', '정문', '사무실', '강의실', '일번 카메라', '이번 카메라', '삼번 카메라',
    '비 동 입구', '에이 동 복도', '주차장 입구', '옥상', '창고', '대기실', '삼층 거실', '현관', '샤워실 앞',
    '야외 정원', '공장 라인', '하역장', '편의점 앞', '상가 통로', '경비실 앞', '이층 계단참', '세탁실',
]
EVAL_LOCATIONS = ['식당 앞', '사층 라운지', '체육관', '비상계단', '정문 경비실', '지하 이층 주차장', '물류 창고', '놀이터', '산책로', '오층 병동']

LIVE = {
    1: ['{L}에 지금 사람 몇 명이야', '지금 {L}에 몇 명 있어요', '{L} 현재 인원 알려줘', '{L} 쪽에 사람 몇 명 보여요',
        '현재 {L} 사람 수 좀 알려 주세요', '{L} 카메라에 지금 몇 사람 잡혀'],
    2: ['{L} 지금 상황 어때', '지금 {L} 화면 상황 알려 줘', '{L} 쪽 현재 무슨 일 있어요', '{L} 실시간으로 어떤지 말해줘',
        '지금 {L} 별일 없죠', '{L} 화면에 지금 뭐가 보여'],
    3: ['{L} 카메라 연결됐어', '{L} 화면 지금 나오고 있어요', '{L} 카메라 끊긴 거 아니지', '{L} 카메라 정상 작동하나요'],
    4: ['{L} 감지 구역에 지금 누구 있어', '지금 {L} 구역 안에 사람 들어가 있어요', '{L} 지정 구역에 사람 있는지 봐줘',
        '{L} 관심 구역 지금 비어 있어'],
}

EVENT_WORDS = {1: ['낙상 후보', '넘어진 기록', '낙상 알림', '쓰러짐 감지'], 2: ['장기 체류 후보', '오래 머문 기록', '체류 알림', '배회 감지'],
               3: ['구역 감지 기록', '구역 침입 알림', '출입 감지', '구역에 들어온 기록'], -1: ['알림', '감지 기록', '경고', '사건 기록']}
TIME_WORDS = {1: ['최근', '아까', '조금 전에'], 2: ['오늘', '오늘 오전에', '오늘 하루'], 3: ['어제', '어제 저녁에', '어제 하루'],
              4: ['지난 한 시간 동안', '한 시간 사이에', '최근 한 시간'], 5: ['이번 주', '이번 주에', '이번 주 동안'], -1: ['']}
STATUS_WORDS = {1: ['검토 안 한', '아직 확인 안 된', '처리 안 된'], 2: ['조치 완료된', '처리 끝난', '확인 끝난'], -1: ['']}
RECORD_FRAMES = ['{T} {L} {S} {E} 보여줘', '{T} {L} {S} {E} 몇 건이에요', '{L} {T} {S} {E} 있었어', '{T} {L} {S} {E}만 찾아 줘',
                 '{T} {L} {S} {E} 목록 좀 알려 주세요', '{L} {S} {E} {T} 몇 개야']


def clean(text):
    return ' '.join(text.split())


def live_rows(locations, rng, per=1):
    rows = []
    for loc in locations:
        for info, frames in LIVE.items():
            for frame in rng.sample(frames, per):
                rows.append({'query': clean(frame.format(L=loc)), 'output': render('<maum_0>', location=loc, info=info),
                             'detail': {1: '사람 수', 2: '상황 요약', 3: '연결 상태', 4: '구역 점유'}[info], 'source': '템플릿'})
    return rows


def record_rows(locations, rng, n):
    rows = []
    for _ in range(n):
        e = rng.choice([1, 1, 2, 3, -1]); t = rng.choice([1, 2, 3, 4, 5, -1]); s = rng.choice([1, 1, 2, -1, -1, -1])
        use_loc = rng.random() < 0.6
        loc = rng.choice(locations) if use_loc else ''
        frame = rng.choice(RECORD_FRAMES)
        text = frame.format(T=rng.choice(TIME_WORDS[t]), L=loc + '에서' if loc else '',
                            S=rng.choice(STATUS_WORDS[s]), E=rng.choice(EVENT_WORDS[e]))
        if frame.startswith('{L}') and loc:
            text = frame.format(T=rng.choice(TIME_WORDS[t]), L=loc, S=rng.choice(STATUS_WORDS[s]), E=rng.choice(EVENT_WORDS[e]))
        detail = {1: '낙상 후보', 2: '장기 체류', 3: '구역 감지', -1: '전체 기록'}[e]
        rows.append({'query': clean(text), 'output': render('<maum_1>', event_type=e, time_range=t, review_status=s,
                                                             location=loc if loc else -1), 'detail': detail, 'source': '템플릿'})
    return rows


def build(seed=7):
    rng = random.Random(seed)
    train = live_rows(TRAIN_LOCATIONS, rng) + record_rows(TRAIN_LOCATIONS, rng, 260)
    rng_eval = random.Random(seed + 1)
    evals = live_rows(EVAL_LOCATIONS, rng_eval) + record_rows(EVAL_LOCATIONS, rng_eval, 50)
    return train, evals


if __name__ == '__main__':
    tr, ev = build()
    print(len(tr), len(ev))
    for r in tr[:5] + tr[-8:]:
        print(r)
