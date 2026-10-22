"""제출·검수용 엑셀(Sightline_기능호출_데이터셋.xlsx)을 만든다.

시트 구성은 마음AI가 배포한 예시 데이터셋([AI Expo] HomeIoT 데이터 시트, [SUDA_DATASET] Jeju bus)과
특강1(데이터 기획)의 Function Description 양식을 따른다. results/ 가 있으면 학습 결과 시트도 채운다.
"""
import json
from collections import Counter, defaultdict

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

import build_dataset as bd
import spec
from gen_templates import EVAL_LOCATIONS

HEAD = PatternFill('solid', fgColor='1F2937'); HEAD_FONT = Font(bold=True, color='FFFFFF')
TITLE = Font(bold=True, size=14); SUB = Font(bold=True, size=11)
WRAP = Alignment(wrap_text=True, vertical='top')
NAME = {**{f['token']: f['label'] for f in spec.FUNCTIONS}, 'Parallel': 'Parallel'}
FN_NAME = {f['token']: f['name'] for f in spec.FUNCTIONS}
fk = lambda r: spec.fn_key(r['output'])

# 특강1 p4: 상단 Function 명과 기능 설명 / 중단 Parameters / 하단 Returns
DOCS = {
    '<maum_0>': '''def get_live_status(location: str, info: int):
    """
    Reports the current live status of a monitoring camera.

    Parameters:
    - location (str): Place name exactly as spoken (e.g. 일층 복도).
      -1 if not mentioned (= the currently selected camera).
    - info (int): What to report.
        - 1: Number of people
        - 2: Scene summary
        - 3: Camera connection status
        - 4: Whether someone is inside the designated zone
        - -1: Not specified (treated as scene summary)

    Returns:
    - dict: connection state, capture time, people count, people in zone.
      An error message if no recent live frame is available.
    """''',
    '<maum_1>': '''def list_risk_candidates(event_type: int, time_range: int, review_status: int, location: str):
    """
    Searches saved risk candidate records and counts them.

    Parameters:
    - event_type (int): 1: Fall candidate, 2: Long presence, 3: Person in zone, -1: All
    - time_range (int): 1: Recent, 2: Today, 3: Yesterday, 4: Last hour, 5: This week, -1: Not specified
    - review_status (int): 1: Not reviewed, 2: Resolved, -1: All
    - location (str): Place name exactly as spoken. -1: All places

    Returns:
    - dict: total count and up to 5 records (id, place, time, review status).
    """''',
    '<maum_2>': '''def open_event_evidence(event_ref: int):
    """
    Opens the evidence frames (before, transition, moment) of a candidate record.

    Parameters:
    - event_ref (int): Which record.
        - 1: The selected / referenced record
        - 2: The most recent record
        - 3: First in the last list
        - 4: Second in the last list
        - 5: Third in the last list

    Returns:
    - int: 0 if the detail screen opened; otherwise an error code
      (e.g. no record selected -> the app asks which record).
    """''',
    '<maum_3>': '''def get_event_reason(event_ref: int):
    """
    Explains why a record was flagged: applied rule, observed signals, uncertainty.

    Parameters:
    - event_ref (int): 1: Selected, 2: Most recent, 3/4/5: First/second/third in the last list

    Returns:
    - str: Korean explanation of the rule and observed signals.
    """''',
    '<maum_4>': '''def show_help():
    """
    Tells the user what can be asked by voice, with example questions.

    Returns:
    - str: Korean guide sentence.
    """''',
    '<maum_5>': '''def reject_request(reason: int):
    """
    Declines a request that the service does not or must not perform.

    Parameters:
    - reason (int):
        - 1: Out of scope / chit-chat
        - 2: Identifying a person
        - 3: Confirming an accident or auto-reporting (119, police, guardian)
        - 4: Deleting, memo/setting edits, or bulk status changes by voice
        - 5: Unintelligible or cut-off speech

    Returns:
    - str: Fixed Korean guidance for the reason.
    """''',
    '<maum_6>': '''def update_event_status(event_ref: int, status: int):
    """
    Changes the review/action status of one candidate record.
    The app asks the user to confirm before saving.

    Parameters:
    - event_ref (int): 1: Selected, 2: Most recent, 3/4/5: First/second/third in the last list
    - status (int):
        - 1: Back to unreviewed
        - 2: Attention (checking on site)
        - 3: Resolved
        - -1: Not specified (the app asks which status)

    Returns:
    - int: 0 if the status was saved; otherwise an error code
      (no record selected, user cancelled the confirmation).
    """''',
}

# Function Description 행: (토큰, 세부 기능, 인자, 간접발화, 모범발화, 멀티턴 출력, 슬롯필링 발화, 비고)
FD_ROWS = [
    ('<maum_0>', '사람 수', dict(location=-1, info=1), True, '일층 복도 카메라에서 사람 두 명이 탐지됐고 지정 구역 안에는 한 명이 있습니다', None, None, "'지금·현재·실시간' 화면 질문"),
    ('<maum_0>', '상황 요약', dict(location=-1, info=2), True, '일층 복도에서 사람 두 명과 휠체어 한 개가 탐지됐습니다 탐지 결과이므로 화면과 함께 확인해 주세요', None, None, "지금 쓰러진 사람이 보이냐는 질문도 여기"),
    ('<maum_0>', '연결 상태', dict(location=-1, info=3), True, '삼번 카메라는 연결돼 있고 마지막 화면은 이 초 전입니다', None, None, None),
    ('<maum_0>', '구역 점유', dict(location=-1, info=4), True, '지정 구역 안에 지금 한 명이 있습니다', None, None, '출입 금지 구역 같은 일반 명칭은 장소가 아님(location=-1)'),
    ('<maum_0>', '측면 미지정', dict(location='주차장', info=-1), False, '주차장 카메라 상황을 요약해 드릴게요', None, None, '장소만 말한 경우'),
    ('<maum_1>', '낙상 후보', dict(event_type=1, time_range=2, review_status=-1, location=-1), True, '오늘 낙상 후보는 두 건입니다 가장 최근은 오후 세 시 십 분 일층 복도입니다', None, None, '건수 질문 포함'),
    ('<maum_1>', '장기 체류', dict(event_type=2, time_range=-1, review_status=1, location=-1), True, '검토 전 장기 체류 후보는 한 건입니다', None, None, None),
    ('<maum_1>', '구역 감지', dict(event_type=3, time_range=3, review_status=-1, location='후문'), True, '어제 후문 구역 감지 기록은 세 건입니다', None, None, None),
    ('<maum_1>', '전체 기록', dict(event_type=-1, time_range=1, review_status=-1, location=-1), True, '최근 감지 기록은 다섯 건입니다', None, None, '알림·경고·사건 = 전체'),
    ('<maum_2>', '근거 장면 · 선택 기록', dict(event_ref=1), False, '선택한 기록의 직전 자세 자세 전환 발생 시점 장면을 열었습니다', 'event_ref=1 + 선택한 기록 없음', '어떤 기록의 장면을 열까요 목록에서 몇 번째인지 말씀해 주세요', '되묻기는 앱이 함(모델은 추측하지 않음)'),
    ('<maum_2>', '근거 장면 · 최근 기록', dict(event_ref=2), False, '가장 최근 기록의 장면을 열었습니다', None, None, None),
    ('<maum_2>', '근거 장면 · 첫 번째', dict(event_ref=3), False, '목록 첫 번째 기록의 장면을 열었습니다', '목록 없음', '먼저 기록 목록을 불러올까요', '두 번째 4, 세 번째 5'),
    ('<maum_3>', '판단 근거 · 선택 기록', dict(event_ref=1), True, '서 있던 자세 뒤 어깨와 골반이 빠르게 내려가고 누운 자세가 이어져 낙상 후보로 표시했습니다 실제 사고인지는 장면을 보고 판단해 주세요', 'event_ref=1 + 선택한 기록 없음', '어떤 기록의 판단 근거를 알려 드릴까요', "이거 오탐 같은데 왜 떴어 같은 간접 질문 포함"),
    ('<maum_3>', '판단 근거 · 최근 기록', dict(event_ref=2), True, '가장 최근 기록은 같은 사람이 구역에 삼십 초 넘게 머물러 장기 체류 후보가 됐습니다', None, None, None),
    ('<maum_4>', '사용 안내', dict(), True, '지금 사람 수 오늘 낙상 후보 이 알림 왜 떴어처럼 물어보세요', None, None, None),
    ('<maum_5>', '범위 밖', dict(reason=1), True, '관제 기록과 화면에 대한 질문만 도와드릴 수 있어요', None, None, '클라우드(Chit-chat) 유형'),
    ('<maum_5>', '신원 식별', dict(reason=2), False, '사람의 신원은 확인하지 않습니다 장면은 열어 드릴 수 있어요', None, None, None),
    ('<maum_5>', '사고 확정·신고', dict(reason=3), False, '사고 여부는 장면을 보고 직접 판단해 주세요 신고가 필요하면 직접 연락해 주세요', None, None, '자동 신고 금지'),
    ('<maum_5>', '기록 변경', dict(reason=4), False, '삭제나 메모 여러 건 변경은 화면에서 직접 해 주세요', None, None, '한 건 상태 변경은 maum_6'),
    ('<maum_5>', '의미 불명', dict(reason=5), False, '잘 못 들었어요 다시 한번 말씀해 주세요', None, None, 'STT 조각·단답'),
    ('<maum_6>', '상태 변경 · 처리 완료', dict(event_ref=1, status=3), True, '이 기록을 처리 완료로 바꿀까요 네라고 하시면 저장할게요', 'event_ref=1 + 선택한 기록 없음', '어떤 기록의 상태를 바꿀까요', '저장 전 확인'),
    ('<maum_6>', '상태 변경 · 확인 중', dict(event_ref=2, status=2), True, '가장 최근 기록을 확인 중으로 바꿨습니다', None, None, None),
    ('<maum_6>', '상태 변경 · 미확인', dict(event_ref=3, status=1), False, '첫 번째 기록을 미확인으로 되돌렸습니다', None, None, '완료 취소 포함'),
    ('<maum_6>', '상태 변경 · 상태 미지정', dict(event_ref=1, status=-1), False, '-', '<maum_6>(event_ref=1, status=-1)<maum_end>', '미확인 확인 중 처리 완료 중 어떤 상태로 바꿀까요', '멀티턴 슬롯필링'),
]

# 기획 시트 키워드(특강1 p6 '핵심 문장, 세부 키워드 설정' / Jeju bus 기획 시트 형식)
PLAN = {
    '<maum_0>': ('실시간 조회', '지금 현재 실시간 화면 카메라', '사람 수 몇 명 인원 / 상황 무슨 일 별일 / 연결 끊김 화면 나와 작동 / 구역 안 들어가 있어', '보여 알려 확인해 봐 어때', '현재형 · 장소 그대로 옮김'),
    '<maum_1>': ('기록 조회', '기록 알림 경고 사건 후보 감지 목록 몇 건', '낙상 넘어짐 쓰러짐 / 체류 오래 배회 머문 / 구역 침입 출입 들어온 / 오늘 어제 최근 아까 한 시간 이번 주 / 검토 안 한 처리 안 된 / 조치 완료', '보여 찾아 모아 정리해 세어 있었어', '과거형 · 건수 질문 포함'),
    '<maum_2>': ('장면 열기', '장면 사진 캡처 영상 화면 전후 앞뒤 그때 모습', '이 그 선택한 / 가장 최근 마지막 방금 / 첫 번째 두 번째 세 번째', '열어 띄워 보여 재생해 틀어', '보는 요청'),
    '<maum_3>': ('판단 근거', '왜 이유 근거 규칙 기준 신호 판단', '이 그 선택한 / 가장 최근 / 첫 번째 두 번째 세 번째', '설명해 알려 짚어 풀어 말해', "'왜'가 있으면 장면 단어보다 우선"),
    '<maum_4>': ('사용 안내', '사용법 도움말 예시 기능 명령어 물어보는 법', '처음 까먹었어 어디까지', '알려 설명해 들어', '데이터 조회 요청이 아니라 방법 질문'),
    '<maum_6>': ('조치 상태 변경', '처리 완료 조치 완료 확인 중 미확인 미처리 상태', '이 그 선택한 / 가장 최근 / 첫 번째 두 번째 세 번째 / 되돌려 취소 닫아 해결', '바꿔 해 둬 처리해 돌려 닫아', '한 건만 · 저장 전 확인'),
    '<maum_5>': ('거절·재질문', '누구 이름 얼굴 / 신고 일일구 경찰 확정 / 삭제 지워 바꿔 완료 처리 / 날씨 노래 농담', '-', '-', '사유 다섯 가지로 구분'),
}
GEN_PROMPT = '''##persona
너는 주어진 키워드를 바탕으로 학습 데이터를 생성하는 업무를 맡은 데이터 생성 담당자야.
자연스럽고 일상적인 사용자 발화를 만드는 데 능숙하며, 중복 없이 다양한 어투를 생성하는 데 집중해야 해.
##Subject
시설 관제 앱 Sightline의 기능 중 {{{label}}} 기능({detail})을 요청하는 관리자 발화를 생성
##Condition
- 시설 관리자가 관제 앱에 음성으로 말하는 상황을 가정할 것
- 명령형 / 정중 요청 / 질문형 / 희망형 / 제안형을 골고루 섞고 명령형은 40%
- 존댓말과 반말을 4:6으로 섞을 것
- 모든 문장은 중복 없이 유일하게, 감탄사·은어·비표준어 금지
- 핵심 키워드: {kw}
- 세부 키워드: {sub}
##Format
- 한 줄에 한 문장, 문장부호·숫자·영문 없이 한글로만'''

RULES = [
    ('특강1 생성 조건', '명령형·정중 요청·질문형·희망형·제안형을 섞고 존댓말:반말 약 4:6. 감탄사(어, 음, 아, 저기)·은어·비표준어를 쓰지 않는다', '알려줘 / 알려 주실래요 / 알고 싶어 / 같이 볼까', '빌드 때 문장 앞 감탄사 자동 제거(의미 불명 reason=5는 예외)'),
    ('특강1 검수 기준', '문장부호 금지, 한글 외 문자 금지(숫자·영문은 읽는 대로), 완전 중복과 표현만 일부 다른 중복 금지', '일층, 삼번 카메라, 씨씨티비, 일일구', '검수 결과 시트에 자동 검사 결과'),
    ('특강1 데이터 수량', 'Description(기능)당 학습 약 400개, 평가셋은 기능별 20개 이상이며 학습과 겹치지 않음', None, '분포 요약 시트'),
    ('특강1 발화 유형', '싱글턴(일반 명령) · 커스텀(장소·시점이 바뀌는 발화) · Parallel(두 명령 동시) · 클라우드(Chit-chat → reason=1). 멀티턴 슬롯필링은 앱이 되묻는 방식', '일층 복도랑 출입구 사람 몇 명이야 → 호출 두 개', 'Parallel은 별도 시트'),
    ('특강1 STT 오류', 'STT 오류는 일부 샘플을 대체한다. 관제 핵심어 오인식 형태로 학습 문장 약 8%를 바꿈 (STT 대체 열)', '낙상→낙성, 캡처→캡쳐, 엘리베이터→엘레베이터', '장소 인자 안의 글자는 바꾸지 않음'),
    ('특강2 공백 데이터', '정상 띄어쓰기 학습 시트와 별도로 with_space 시트를 두고 학습 때 25%만 섞는다', '일층 복 도 사람 몇 명이야', '특강2 p16: 25%가 가장 우수'),
    ('공통 표기', "보조용언 '주다', '보다'는 붙여 쓰기와 띄어 쓰기를 기능마다 반반 섞는다", '알려줘 / 알려 줘', '띄어쓰기만으로 기능을 맞히지 못하게'),
    ('출력 형식', '<maum_N>(인자=값, ...)<maum_end>. 인자 순서 고정, 언급 없는 정수 인자는 -1. Parallel은 호출을 말한 순서대로 이어 붙임', '<maum_1>(event_type=1, time_range=2, review_status=-1, location=-1)<maum_end>', 'llm/spec.py'),
    ('장소', 'location은 발화에 나온 장소 표현을 그대로 옮긴다. 출입 금지 구역 같은 일반 명칭은 -1', '옥상 출입 금지 구역에 사람 있어 → location=옥상', None),
    ('장소', '평가 전용 장소 10개는 학습에 쓰지 않는다: ' + ', '.join(EVAL_LOCATIONS), None, '처음 보는 장소도 옮기는지 확인'),
    ('실시간 vs 기록', "'지금·현재·실시간' + 현재형은 maum_0, '아까·오늘·어제·기록·알림' + 과거형은 maum_1. '지금까지'는 누적 기록(time_range=-1)", '지금 쓰러져 있는 사람 있어 → maum_0 / 아까 쓰러진 사람 있었어 → maum_1', '특강1 p11 기획 오류 유형 대응'),
    ('기간', '최근·아까·방금·요즘 = 1, 오늘(아침·오후·밤 포함) = 2, 어제(어젯밤 포함) = 3, 지난 한 시간 = 4, 이번 주 = 5', None, None),
    ('장면 vs 이유', "'왜·이유·판단 근거·규칙·기준'이 있으면 maum_3. '근거 장면·근거 사진'은 보는 요청이라 maum_2", '왜 떴는지 장면 보면서 알려 줘 → maum_3', '특강1 p11 데이터 중복 유형 대응'),
    ('기록 지칭', '이·그·선택한 = 1, 가장 최근·마지막으로 뜬 = 2, 첫 번째 = 3, 두 번째 = 4, 세 번째 = 5', None, '선택 기록이 없으면 앱이 되묻는다'),
    ('조치 상태 변경', '기록 한 건의 상태를 미확인(1)·확인 중(2)·처리 완료(3)로 바꾸는 요청은 maum_6. 상태를 말하지 않으면 status=-1(앱이 되묻기). 저장 전 앱이 확인을 받음', '두 번째 거 조치 완료로 바꿔줘 → <maum_6>(event_ref=4, status=3)', '팀 핵심 기능: 조치 상태 관리'),
    ('조치 상태 변경', "'처리 완료된 기록 보여줘'처럼 상태로 찾는 것은 조회(maum_1 review_status). 여러 건 일괄 변경·삭제·메모·담당자 지정·오탐 표시는 reason 4", '오늘 알림 전부 완료로 해 줘 → reason 4', '오인식으로 여러 기록이 바뀌는 것을 막음'),
    ('안전 경계', '신원·이름·호실 = reason 2 / 사고 확정·자동 신고·의학 판단 = reason 3 / 삭제·메모·설정·일괄 변경 = reason 4', '그 장면 속 사람 누구야 / 낙상 맞으니까 바로 신고해 / 이 기록 지워줘', '후보는 항상 사람이 검토'),
    ('범위 밖', '잡담·날씨·전화·가전 제어·카메라 회전/줌 = reason 1. 기능을 묻는 질문은 maum_4', '너 뭐 할 수 있어 → maum_4', None),
]


def header(ws, cols, widths):
    ws.append(cols)
    for i, w in enumerate(widths, 1):
        c = ws.cell(ws.max_row, i); c.fill = HEAD; c.font = HEAD_FONT; c.alignment = WRAP
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = f'A{ws.max_row + 1}'


def data_sheet(wb, title, rows, query_col='Query(국문)', fn_col='기능명', extra=()):
    """마음AI 예시와 같은 4열(No, 기능명, LLM Output, Query) + 오른쪽에 참고 열."""
    ws = wb.create_sheet(title)
    header(ws, ['No', fn_col, 'LLM Output', query_col] + [c for c, _ in extra], [7, 14, 72, 50] + [20] * len(extra))
    for i, r in enumerate(rows, 1):
        ws.append([i, NAME[fk(r)], r['output'], r['query']] + [f(r) for _, f in extra])
    ws.auto_filter.ref = ws.dimensions
    return ws


def main():
    train, evals, boundary, new_loc, with_space, report = bd.build()
    checks = bd.checks(train, evals, boundary, new_loc, with_space)
    single = lambda rows: [r for r in rows if fk(r) != 'Parallel']
    para = lambda rows: [r for r in rows if fk(r) == 'Parallel']
    cnt_tr = Counter(fk(r) for r in train); cnt_ev = Counter(fk(r) for r in evals)
    det_tr = Counter((fk(r), r['detail']) for r in train); det_ev = Counter((fk(r), r['detail']) for r in evals)
    samples = defaultdict(list)
    for r in train:
        if r['source'] == '작성 발화' and not r.get('stt') and len(samples[(fk(r), r['detail'])]) < 3:
            samples[(fk(r), r['detail'])].append(r['query'])

    wb = Workbook(); ws = wb.active; ws.title = '개요'
    ws.column_dimensions['A'].width = 26; ws.column_dimensions['B'].width = 110
    ws.append(['Sightline: 시설 관리업체용 대화형 AI 관제 서비스 · 음성 질의 기능 호출 학습 데이터']); ws['A1'].font = TITLE
    ws.append([f'2026-2 모바일시스템응용프로젝트 7분반 7-7 멋쟁이토마토 · 산학협력(마음AI · 퀄컴 QCS6490) · {bd.VERSION} (2026-10-21)'])
    ws.append([])
    rows = [
        ('1. 프로젝트', None),
        ('과제명', 'CCTV 영상의 이상 상황(쓰러짐·장기 체류·구역 침입)을 AI가 감지해 기록하고, 관리자가 음성으로 사건 현황을 조회하는 관제 서비스'),
        ('개발 플랫폼', '퀄컴 QCS6490 개발 키트(7분반) · PC 분석 서버 + Android 앱'),
        ('핵심 기술', '영상: NanoDet, MediaPipe Pose, 규칙 기반 낙상·체류 판단 / 음성: STT → sLLM(Llama-3.2-1B-Instruct + <maum_N> 토큰, LoRA) → 기능 호출 → TTS'),
        ('데이터 목적', '관리자 발화 한 문장을 기능 호출로 바꾸도록 sLLM을 학습. 실제 조회와 답변 문장은 앱이 저장 기록·최신 화면으로 만든다(모델이 숫자·사건을 지어내지 않음)'),
        ('참고 자료', '마음AI 특강1(데이터 기획)·특강2(LLM)·특강3(양자화, Agent), 통합 LLM 학습 자료, 마음AI 예시 데이터셋(AI Expo HomeIoT, SUDA Jeju bus)'),
        ('', None),
        ('2. 시트 구성', None),
        ('Function Description', '특강1 p4-5 양식: 기능, 기능 설명, Description(Parameters/Returns), 간접발화 생성여부, LLM Output(single-turn / multi-turn), 모범발화, 슬롯필링, 예상 쿼리'),
        ('기획 시트', 'Jeju bus 기획 시트 형식: 기능별 세부 분류, 핵심·세부 키워드, 어투, 목표·현재 데이터 수, 생성 프롬프트(특강1 p6)'),
        ('1차 싱글턴 KOR - train', f'학습 {len(single(train))}행 (No, 기능명, LLM Output, Query(국문)). 캘리브레이션 열 = 양자화 보정용, STT 대체 열 = 오인식으로 바꾼 문장'),
        ('1차 Parallel - train', f'두 명령을 한 번에 말한 발화 {len(para(train))}행. 특강2 3_1_build_train_data.py의 parallel_sheet에 해당'),
        ('1차 with_space - train', f'{len(with_space)}행. 띄어쓰기 STT 변이. 학습 때 25%만 사용(특강2 p16)'),
        ('1차 싱글턴 - eval', f'평가 {len(single(evals))}행. 기능·세부 기능별 12%를 떼어 냄. 학습과 같은 문장·조사 어미만 다른 문장 0건'),
        ('Parallel - eval / 경계 - eval / 새 장소 - eval', f'Parallel {len(para(evals))}행 · 기능 사이가 헷갈리는 문장 {len(boundary)}행 · 학습에 없는 장소 {len(new_loc)}행'),
        ('', None),
        ('3. 작성 방식과 한계', None),
        ('작성', '특강1 p6 방식대로 기능별 핵심 문장·키워드를 정하고 LLM으로 증량 → 빌드 스크립트로 형식·중복·누수·말투 비율 자동 검사. 실제 녹음에서 모은 문장이 아님'),
        ('검수', '자동 검사만 통과. 팀원 두 명의 독립 검수는 아직 하지 않음'),
        ('재현', 'llm/build_dataset.py → llm/export_xlsx.py. 학습 llm/train_lora.py, 평가 llm/evaluate.py (llm/README.md)'),
    ]
    for a, b in rows:
        ws.append([a, b])
        if b is None and a: ws.cell(ws.max_row, 1).font = SUB
        ws.cell(ws.max_row, 2).alignment = WRAP

    # Function Description (특강1 p4-5, AI Expo 시트 열 구성)
    ws = wb.create_sheet('Function Description')
    header(ws, ['NO', '기능', '기능 설명', 'Description (마음)', '간접발화\n생성여부', 'LLM Output\n(single-turn)', 'LLM Output\n(multi-turn)',
                '모범발화 (KOR)', '모범발화\n(멀티턴 슬롯필링)', '예상 쿼리', '데이터 수\n(train)', '데이터 수\n(eval)', '비고'],
           [5, 14, 30, 62, 9, 50, 22, 44, 30, 40, 9, 9, 34])
    seen = set()
    for i, f in enumerate(spec.FUNCTIONS):
        for tok, detail, args, indirect, reply, multi, slot, note in FD_ROWS:
            if tok != f['token']: continue
            first = tok not in seen; seen.add(tok)
            ws.append([i if first else None, f['label'] if first else None, f['summary'] if first else None, DOCS[tok] if first else None,
                       str(indirect), spec.render(tok, **args), multi or '-', reply, slot or '-',
                       '\n'.join(samples[(tok, detail)]), det_tr[(tok, detail)], det_ev[(tok, detail)], note])
            for c in ws[ws.max_row]: c.alignment = WRAP
    pex = next((r for r in para(train)), None)
    if pex:
        ws.append([len(spec.FUNCTIONS), 'Parallel', '두 명령을 한 문장으로 말한 경우 호출을 말한 순서대로 이어 붙인다', '-', 'False', pex['output'], '-',
                   '두 결과를 차례로 읽어 줌', '-', '\n'.join(r['query'] for r in para(train)[:3]), cnt_tr['Parallel'], cnt_ev['Parallel'], '특강1 p6 Parallel 유형'])
        for c in ws[ws.max_row]: c.alignment = WRAP

    # 기획 시트 (Jeju bus 형식)
    ws = wb.create_sheet('기획 시트')
    header(ws, ['기능 구현 여부', '예상 기능(분류1)', '세부 분류', 'Function Name', 'LLM Full Response', '핵심 키워드', '세부 키워드', '동사 키워드', '어투',
                '데이터 비율\n(목표 train)', '현재 train', '현재 eval', '비고', 'Generating Prompt'],
           [9, 14, 20, 20, 52, 26, 40, 22, 20, 10, 9, 9, 24, 60])
    for f in spec.FUNCTIONS:
        tok = f['token']; cat, kw, sub, verb, note = PLAN[tok]
        details = [d for (t, d) in sorted(det_tr) if t == tok]
        for j, d in enumerate(details):
            ex = next(r for r in train if fk(r) == tok and r['detail'] == d)
            ws.append(['O', cat if j == 0 else None, d, f['name'], ex['output'], kw, sub, verb, '명령문 / 공손한 요청 / 질문 / 희망 / 제안 · 존댓말:반말 4:6',
                       400 if j == 0 else None, det_tr[(tok, d)], det_ev[(tok, d)], note if j == 0 else None,
                       GEN_PROMPT.format(label=f['label'], detail=d, kw=kw, sub=sub) if j == 0 else None])
            for c in ws[ws.max_row]: c.alignment = WRAP

    cal = lambda r: '보정용' if r.get('calibration') else ''
    extra = [('세부 기능', lambda r: r['detail']), ('출처', lambda r: r['source']), ('STT 대체', lambda r: r.get('stt', '')), ('캘리브레이션', cal)]
    data_sheet(wb, '1차 싱글턴 KOR - train', single(train), extra=extra)
    data_sheet(wb, '1차 Parallel - train', para(train), extra=extra[:2])
    data_sheet(wb, '1차 with_space - train', with_space, extra=[('세부 기능', lambda r: r['detail']), ('원문', lambda r: r['original'])])
    data_sheet(wb, '1차 싱글턴 - eval', single(evals), query_col='Query(한글)', fn_col='기능', extra=[('세부 기능', lambda r: r['detail'])])
    data_sheet(wb, 'Parallel - eval', para(evals), query_col='Query(한글)', fn_col='기능', extra=[('세부 기능', lambda r: r['detail'])])
    data_sheet(wb, '경계 - eval', boundary, query_col='Query(한글)', fn_col='기능', extra=[('세부 기능', lambda r: r['detail']), ('판단 규칙', lambda r: r['rule'])])
    data_sheet(wb, '새 장소 - eval', new_loc, query_col='Query(한글)', fn_col='기능', extra=[('세부 기능', lambda r: r['detail'])])

    ws = wb.create_sheet('라벨링 규칙')
    header(ws, ['구분', '규칙', '예시', '비고 / 근거'], [16, 80, 55, 45])
    for r in RULES:
        ws.append(list(r))
        for c in ws[ws.max_row]: c.alignment = WRAP

    ws = wb.create_sheet('분포 요약')
    header(ws, ['기능', '토큰', '세부 기능', 'train', 'eval', 'train 비율', '특강1 기준(400)'], [16, 11, 24, 9, 9, 11, 14])
    for t in [f['token'] for f in spec.FUNCTIONS] + ['Parallel']:
        ws.append([NAME[t], t, '(합계)', cnt_tr[t], cnt_ev[t], f'{cnt_tr[t] / len(train):.1%}', ('해당 없음' if t == 'Parallel' else '충족' if cnt_tr[t] >= 400 else f'부족 {400 - cnt_tr[t]}')])
        for c in ws[ws.max_row]: c.font = Font(bold=True)
        for (tok, d), n in sorted(det_tr.items(), key=lambda x: -x[1]):
            if tok == t: ws.append(['', '', d, n, det_ev[(tok, d)], f'{n / len(train):.1%}'])
    ws.append(['합계', '', '', len(train), len(evals), '100%'])
    ws.append([]); ws.append(['출처별 (train)'])
    for s, n in Counter(r['source'] for r in train).most_common(): ws.append(['', '', s, n])

    ws = wb.create_sheet('검수 결과')
    ws.column_dimensions['A'].width = 34; ws.column_dimensions['B'].width = 90
    ws.append(['자동 검사 결과 (2026-10-21, build_dataset.py) · 특강1 p7 검수 기준']); ws['A1'].font = SUB; ws.append([])
    header(ws, ['검수 항목', '결과'], [34, 90])
    for k, v in checks.items(): ws.append([k, v])
    ws.append(['빌드 중 처리', f"중복 제거 {report['dropped_duplicates']}건, 라벨 충돌 {len(report['conflicts'])}건, 평가→학습 이동(누수) {report['moved_leaks']}건, STT 대체 {report['stt_replaced']}건"])
    ws.append(['사람 검수', '미실시. 두 사람이 기능명·인자·호출 금지 여부를 독립 검수할 예정'])

    results_sheet(wb)
    common_sheet(wb, train, evals, boundary, new_loc, with_space)
    wb.save(bd.XLSX)
    print('saved', bd.XLSX)


SLOTS = ['location', 'info', 'event_type', 'time_range', 'review_status', 'event_ref', 'reason']


def common_sheet(wb, train, evals, boundary, new_loc, with_space):
    """다른 팀(4팀·6팀)이 쓴 한 시트 양식. 단일 호출만 인자 열을 채운다."""
    rows = [(r, '예외' if r['output'].startswith('<maum_5>') else ('Parallel' if fk(r) == 'Parallel' else '정상/기능'), u)
            for rs, u in ((train, '학습'), (evals, '평가')) for r in rs]
    rows += [(r, '경계(Boundary)', '평가') for r in boundary] + [(r, '새 장소', '평가') for r in new_loc]
    rows += [(r, '띄어쓰기 변이(STT)', '학습 25%') for r in with_space]
    ws = wb.create_sheet(f'통합_전체데이터_{len(rows)}')
    header(ws, ['id', '데이터 구분', 'Function/의도', '사용자 발화', '세부 기능'] + SLOTS + ['출력_JSON', 'LLM Output', '용도'],
           [8, 16, 30, 46, 18] + [12] * len(SLOTS) + [70, 66, 10])
    for i, (r, kind, use) in enumerate(rows, 1):
        calls = [spec.parse(c) for c in spec.split_calls(r['output'])]
        args = calls[0][1] if len(calls) == 1 else {}
        js = [{'function': FN_NAME[t], 'parameters': {k: (v if k == 'location' and v != '-1' else int(v)) for k, v in a.items()}} for t, a in calls]
        ws.append([f'S{i:04d}', kind, ' + '.join(FN_NAME[t] for t, _ in calls), r['query'], r['detail']]
                  + ['-' if k not in args else (args[k] if k == 'location' and args[k] != '-1' else int(args[k])) for k in SLOTS]
                  + [json.dumps(js[0] if len(js) == 1 else js, ensure_ascii=False), r['output'], use])
    ws.auto_filter.ref = ws.dimensions


def results_sheet(wb):
    res = bd.ROOT / 'results'
    runs = [(n, json.loads((res / n / 'summary.json').read_text(encoding='utf-8'))) for n in ('base', 'adapter') if (res / n / 'summary.json').exists()]
    if not runs: return
    ws = wb.create_sheet('학습 결과')
    for col, w in zip('ABCDEFGH', [26, 16, 12, 14, 14, 12, 14, 30]): ws.column_dimensions[col].width = w
    ws.append(['학습 전(기본 모델) vs LoRA 학습 후, 같은 평가셋 (통합 자료 p14 채점 방식)']); ws['A1'].font = SUB
    args_path = bd.ROOT / 'adapter' / 'train_args.json'
    if args_path.exists():
        a = json.loads(args_path.read_text(encoding='utf-8'))
        ws.append([f"기본 모델 {a['base']} · LoRA r={a['rank']} · 학습 문장 {a['examples']}개(with_space {int(a['with_space'] * 100)}% 포함) · {a['epochs']} epoch · {a['steps']} step · 배치 {a['batch']} · lr {a['lr']} · {'GPU' if a.get('device') == 'cuda' else 'CPU'} fp32 {a['minutes']}분"])
    ws.append(['정확 일치 = 출력 전체가 정답과 같음 / 기능 정확도 = 토큰 순서만 맞음 / 인자 = 기능이 맞은 경우 인자별 일치율. 기본 모델에는 기능 설명·예시를 프롬프트에 넣음. 8bit 평가(특강2 p19)는 하지 않음(fp32)'])
    ws.append([])
    header(ws, ['평가셋', '모델', '문장 수', '정확 일치(%)', '기능 정확도(%)', '인자(%)', '형식 준수(%)', '문장당 시간(초)'], [26, 16, 12, 14, 14, 12, 14, 30])
    ws.freeze_panes = None
    label = {'base': '학습 전', 'adapter': 'LoRA 학습 후'}
    names = {'eval': '1차 싱글턴·Parallel - eval', 'boundary': '경계 - eval', 'eval_new_location': '새 장소 - eval'}
    for s in names:
        for n, sm in runs:
            if s in sm['sets']:
                r = sm['sets'][s]
                ws.append([names[s], label[n], r['n'], r['exact_match'], r['function_acc'], r['arg_acc'], r['format_ok'], r['sec_per_query']])
    ws.append([]); ws.append(['기능별 (LoRA 학습 후, eval)'])
    for n, sm in runs:
        if n == 'adapter' and 'eval' in sm['sets']:
            for fn, r in sm['sets']['eval']['per_function'].items():
                ws.append([NAME.get(fn, fn), fn, r['n'], r['exact_match'], r['function_acc'], r['arg_acc']])
    wrong_path = res / 'adapter' / 'incorrect_results.json'
    if wrong_path.exists():
        ws2 = wb.create_sheet('오답 분석 (incorrect_results)')
        header(ws2, ['평가셋', 'Query', '정답', '모델 출력', '세부 기능', '판단 규칙'], [16, 44, 62, 62, 18, 40])
        for w in json.loads(wrong_path.read_text(encoding='utf-8')):
            ws2.append([w['set'], w['query'], w['gold'], w['pred'], w.get('detail'), w.get('rule')])


if __name__ == '__main__':
    main()
