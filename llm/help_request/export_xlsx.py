"""마음AI 전달용 엑셀(Sightline_구조요청_데이터셋.xlsx)을 만든다.

python help_request/export_xlsx.py   (build_dataset.py 다음에)
시트 구성은 기존 관리자 조회 데이터셋(llm/export_xlsx.py)과 같은 마음AI 예시 양식을 따른다.
results/ 가 있으면(Colab 학습 후) 학습 결과 시트도 채운다.
"""
import json
from collections import Counter
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

import build_dataset as bd
import spec

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'dataset'
HEAD = PatternFill('solid', fgColor='1F2937'); HEAD_FONT = Font(bold=True, color='FFFFFF')
TITLE = Font(bold=True, size=14)
WRAP = Alignment(wrap_text=True, vertical='top')
LABEL = {f['token']: f['label'] for f in spec.FUNCTIONS}
NAME = {f['token']: f['name'] for f in spec.FUNCTIONS}

DOCS = {
    '<maum_0>': '''def request_help(situation: int, who: int):
    """
    Sends an emergency alert to the facility manager when someone on site asks for help.
    The place comes from the camera/microphone that heard it, not from the speech.

    Parameters:
    - situation (int):
        - 1: Fall, drop from height, collapse
        - 2: Injury, bleeding, pain
        - 3: Caught in a machine, trapped, crushed
        - 4: Fire, smoke, gas
        - 5: Breathing trouble, unconscious, chest pain, seizure
        - -1: Not mentioned (only "help me")
    - who (int): 1: The speaker, 2: Someone else, -1: Unknown

    Returns:
    - int: 0 if the alert was sent. The board then says "관리자에게 알렸습니다".
    """''',
    '<maum_1>': '''def cancel_help():
    """
    Marks the latest help request from this device as "cancelled on site".
    The alert is not deleted; the manager decides.

    Returns:
    - int: 0 if a recent request was found and marked.
    """''',
    '<maum_2>': '''def not_emergency(reason: int):
    """
    Ignores speech that is not an emergency. Nothing is recorded.

    Parameters:
    - reason (int):
        - 1: Everyday or work talk ("불 좀 꺼 줘" = turn off the light)
        - 2: Song, broadcast, video audio or a request to play it
        - 3: Exaggeration, joke, test, drill
        - 4: Past events, hypotheticals, someone else's story
        - 5: Non-urgent help ("help me carry this box")

    Returns:
    - None
    """''',
}

FD_ROWS = [
    ('<maum_0>', '외침만', dict(situation=-1, who=-1), '살려주세요', '관리자에게 알렸습니다 곧 도착합니다'),
    ('<maum_0>', '넘어짐 · 본인', dict(situation=1, who=1), '넘어졌는데 혼자 못 일어나요', '관리자에게 알렸습니다 움직이지 말고 기다려 주세요'),
    ('<maum_0>', '넘어짐 · 다른 사람', dict(situation=1, who=2), '사람이 쓰러졌어요 도와주세요', '관리자에게 알렸습니다'),
    ('<maum_0>', '다침', dict(situation=2, who=1), '손을 베였어요 피가 너무 많이 나요', '관리자에게 알렸습니다'),
    ('<maum_0>', '끼임 · 갇힘', dict(situation=3, who=1), '엘리베이터에 갇혔어요', '관리자에게 알렸습니다'),
    ('<maum_0>', '화재 · 가스', dict(situation=4, who=-1), '불이야', '관리자에게 알렸습니다 가까운 출구로 대피하세요'),
    ('<maum_0>', '호흡 · 의식', dict(situation=5, who=2), '사람이 숨을 안 쉬어요', '관리자에게 알렸습니다'),
    ('<maum_1>', '요청 취소', dict(), '괜찮아요 혼자 일어났어요 안 오셔도 돼요', '관리자에게 취소 요청을 전했습니다'),
    ('<maum_2>', '일상 대화', dict(reason=1), '불 좀 꺼 줘', '-'),
    ('<maum_2>', '노래 · 방송', dict(reason=2), '살려주세요 노래 틀어 줘', '-'),
    ('<maum_2>', '과장 · 연습', dict(reason=3), '배고파 죽겠다 살려 줘', '-'),
    ('<maum_2>', '지난 일 · 가정', dict(reason=4), '어제 계단에서 넘어질 뻔했어', '-'),
    ('<maum_2>', '비위급 도움', dict(reason=5), '이 박스 좀 같이 들어 줄래요', '-'),
]

PLAN = [
    ('<maum_0>', '살려 도와 구해 와 주세요 불러 주세요 일일구 구급차 위급 응급', '넘어 쓰러 떨어 굴러 / 다쳐 피 부러 베 데 / 끼 갇혀 깔려 / 불 연기 가스 / 숨 의식 가슴 경련', '외침(아악 으악 저기요) · 장소(여기 삼층 계단인데요) · 재촉(빨리요 제발요) · 반복'),
    ('<maum_1>', '괜찮아요 안 오셔도 돼요 취소 잘못 말했어요', '혼자 일어났어요 문 열렸어요 불 껐어요', '사과(죄송해요) · 짧은 말'),
    ('<maum_2>', '불 꺼 / 살려(은어) / 노래 뉴스 / 훈련 테스트 / 어제 만약 / 들어 줘 옮겨 줘', '핵심어가 들어 있지만 위급이 아닌 말', '반말 · 일상 어투'),
]

RULES = [
    ('출력 형식', '<maum_N>(인자=값, ...)<maum_end>. 인자 순서 고정, 언급 없는 정수 인자는 -1', '<maum_0>(situation=1, who=2)<maum_end>', 'help_request/spec.py'),
    ('구조 요청', '위급 상황을 알리거나 도움을 외치는 말은 모두 maum_0. 상황 문구가 없으면 situation=-1', '살려주세요 → situation=-1, who=-1', '놓치는 것보다 한 번 더 알리는 쪽'),
    ('situation', '1 넘어짐·추락·쓰러짐 / 2 다침·출혈·통증 / 3 끼임·갇힘·깔림 / 4 화재·연기·가스 / 5 호흡·의식 이상·가슴 통증·경련', '가슴을 잡고 쓰러졌어요 → 5 (원인 증상 우선)', None),
    ('who', '말하는 사람이 겪으면 1(주어 없는 “넘어졌어요” 포함), 남이 겪으면 2, 화재처럼 대상이 없으면 -1', '사람이 쓰러졌어요 → 2', None),
    ('요청 취소', '방금 한 요청을 거두는 말은 maum_1. 알림은 지우지 않고 “현장 취소 요청”만 붙인다', '괜찮아요 안 오셔도 돼요', '판단은 관리자'),
    ('해당 없음', '핵심어가 있어도 위급이 아니면 maum_2. 불=조명, 살려=은어, 노래·뉴스, 과장·훈련, 지난 일·가정, 짐 들어 달라는 도움', '불 좀 꺼 줘 → reason=1', '오경보 줄이기'),
    ('장소', '장소는 인자로 받지 않는다. 마이크가 달린 카메라 위치를 서버가 붙인다', '여기 삼층 계단인데요 넘어졌어요 → situation=1, who=1', None),
    ('표기', '한글만 쓴다(숫자는 읽는 대로: 일일구). 감탄사·외침은 현장 발화 그대로 남긴다', '아악 살려주세요', '기존 조회 데이터와 다른 점'),
    ('STT 대체', '핵심어를 잘못 들린 형태로 바꾼 학습 문장을 넣는다(STT 대체 열)', '살려주세요 → 살려주세여, 넘어졌어요 → 너머졌어요', None),
    ('공백 데이터', 'with_space 시트는 띄어쓰기가 무너진 STT 변이. 학습 때 25%만 섞는다', '살려주세요사람이쓰러졌어요', None),
    ('평가셋 분리', '평가셋은 학습에 쓰지 않은 상황 문구·외침·취소 문구로만 만든다. 경계 평가셋은 사람이 정답을 정한 헷갈리는 쌍', None, '외운 문구가 아니라 처음 듣는 말 구분'),
]


def header(ws, cols, widths):
    ws.append(cols)
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
        c = ws.cell(row=ws.max_row, column=i); c.fill = HEAD; c.font = HEAD_FONT; c.alignment = WRAP
    ws.freeze_panes = ws.cell(row=ws.max_row + 1, column=1)


def load(name):
    p = DATA / f'{name}.jsonl'
    return [json.loads(l) for l in p.read_text(encoding='utf-8').splitlines() if l.strip()]


def data_sheet(wb, title, rows, extra=False):
    ws = wb.create_sheet(title)
    cols = ['No', '기능명', 'LLM Output', 'Query(한글)', '세부 기능']
    widths = [7, 16, 46, 60, 26]
    if extra:
        cols += ['STT 대체(원문)', '캘리브레이션']; widths += [44, 12]
    header(ws, cols, widths)
    calib = {r['query'] for r in load('calibration')} if extra else set()
    for i, r in enumerate(rows, 1):
        line = [i, NAME[r['output'][:8]], r['output'], r['query'], r['detail']]
        if extra:
            line += [r.get('stt', ''), 'O' if r['query'] in calib else '']
        ws.append(line)
    return ws


def main():
    train, ev, boundary, space, recording = (load(n) for n in ('train', 'eval', 'boundary', 'with_space', 'recording'))
    checks = json.loads((DATA / 'checks.json').read_text(encoding='utf-8'))
    wb = Workbook()

    ws = wb.active; ws.title = '개요'
    ws.column_dimensions['A'].width = 22; ws.column_dimensions['B'].width = 100
    ws.append(['Sightline 현장 구조 요청 기능 호출 데이터셋']); ws['A1'].font = TITLE
    for k, v in [
        ('팀', '7분반 7-7 멋쟁이토마토 (산학협력 · 마음AI)'),
        ('목적', '카메라 옆 보드(SUDA)가 현장에서 들은 말이 구조 요청인지 판단해 기능 호출 한 줄로 바꾼다. “살려주세요” → 관리자 긴급 알림 + 현장 안내'),
        ('기존 데이터와 관계', '관리자 음성 조회 7개 기능(Sightline_기능호출_데이터셋.xlsx)과 별개. 이 파일은 구조 요청 기능만 담는다'),
        ('기능', ' / '.join(f"{f['token']} {f['label']}" for f in spec.FUNCTIONS)),
        ('수량', f"학습 {len(train)} · 평가 {len(ev)} · 경계 평가 {len(boundary)} · with_space {len(space)} · 캘리브레이션 500 · 녹음 목록 {len(recording)}"),
        ('작성 방식', f'상황 문구 {len(bd.CLAUSES)}개 + 외침·장소·재촉 말 조합으로 생성하고 자동 검사만 통과했다. 경계 평가셋 {len(boundary)}개는 사람이 정답을 정했다'),
        ('한계', '실제 현장 녹음에서 모은 문장이 아니다. 사람 검수 전이며, 녹음 목록 140문장으로 실제 발화·STT 결과를 모아 보강한다'),
        ('시트', '개요 · Function Description · 기획 시트 · Function_Data_싱글턴 · with_space · Eval_Set · 경계_평가셋 · 녹음_목록 · 라벨링 규칙 · 분포 요약 · 검수 결과'),
    ]:
        ws.append([k, v]); ws.cell(row=ws.max_row, column=2).alignment = WRAP

    ws = wb.create_sheet('Function Description')
    header(ws, ['Function', '세부 기능', 'Description', 'LLM Output (single-turn)', '모범발화', '현장 응답(TTS)', '서버 처리'], [16, 18, 70, 46, 36, 34, 50])
    for tok, detail, args, query, reply in FD_ROWS:
        ws.append([NAME[tok], detail, DOCS[tok], spec.render(tok, **args), query, reply, next(f['app'] for f in spec.FUNCTIONS if f['token'] == tok)])
        for c in ws[ws.max_row]: c.alignment = WRAP

    ws = wb.create_sheet('기획 시트')
    header(ws, ['기능', '핵심 키워드', '세부 키워드', '어투 · 변형', '학습 수량', '평가 수량'], [16, 46, 60, 50, 10, 10])
    tr_n = Counter(r['output'][:8] for r in train); ev_n = Counter(r['output'][:8] for r in ev)
    for tok, kw, sub, tone in PLAN:
        ws.append([LABEL[tok], kw, sub, tone, tr_n[tok], ev_n[tok]])
        for c in ws[ws.max_row]: c.alignment = WRAP

    data_sheet(wb, 'Function_Data_싱글턴', train, extra=True)
    data_sheet(wb, 'with_space', space)
    data_sheet(wb, 'Eval_Set', ev)
    ws = data_sheet(wb, '경계_평가셋', boundary)

    ws = wb.create_sheet('녹음_목록')
    header(ws, ['No', '녹음자', 'Query(읽을 문장)', '정답 LLM Output', '세부 기능', '거리(m)', '소음', 'STT 결과(Whisper)', 'STT 결과(SUDA)', 'CER', '기능 호출 결과'],
           [6, 9, 52, 44, 24, 8, 10, 40, 40, 8, 40])
    for r in recording:
        ws.append([r['no'], r['speaker'], r['query'], r['output'], r['detail'], '', '', '', '', '', ''])

    ws = wb.create_sheet('라벨링 규칙')
    header(ws, ['항목', '규칙', '예시', '비고'], [16, 80, 52, 30])
    for line in RULES:
        ws.append(list(line))
        for c in ws[ws.max_row]: c.alignment = WRAP

    ws = wb.create_sheet('분포 요약')
    header(ws, ['구분', '세부 기능', '학습', '평가'], [16, 34, 10, 10])
    tr_d = Counter(r['detail'] for r in train); ev_d = Counter(r['detail'] for r in ev)
    for tok in spec.TOKENS:
        details = sorted({r['detail'] for r in train + ev if r['output'][:8] == tok}, key=lambda d: -tr_d[d])
        for d in details:
            ws.append([LABEL[tok], d, tr_d[d], ev_d[d]])
    ws.append(['합계', '', len(train), len(ev)])

    ws = wb.create_sheet('검수 결과')
    header(ws, ['검사', '결과'], [30, 60])
    for k, v in [('출력 형식 오류', checks['format_errors']), ('한글 외 문자', len(checks['non_hangul'])), ('학습-평가 중복', checks['train_eval_overlap']),
                 ('평가 상황 문구가 학습에 없음', 'O' if checks['eval_clauses_unseen'] else 'X'), ('STT 대체 문장', checks['stt_swapped']),
                 ('사람 검수', '아직 안 함')]:
        ws.append([k, str(v)])

    res = ROOT / 'results'
    if res.exists():
        ws = wb.create_sheet('학습 결과')
        header(ws, ['모델', '평가셋', '문장', '정확 일치(%)', '기능(%)', '인자(%)'], [16, 16, 8, 12, 10, 10])
        for name in ('base', 'adapter'):
            p = res / name / 'summary.json'
            if p.exists():
                for s, v in json.loads(p.read_text(encoding='utf-8'))['sets'].items():
                    ws.append([name, s, v['n'], v['exact_match'], v['function_acc'], v['arg_acc']])

    out = ROOT / 'Sightline_구조요청_데이터셋.xlsx'
    wb.save(out)
    print('saved', out, [w.title for w in wb.worksheets])


if __name__ == '__main__':
    main()
