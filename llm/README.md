# Sightline 음성 명령 → 기능 호출 sLLM (데이터셋 · LoRA)

관리자가 말한 한국어 문장 하나를 기능 호출 한 줄로 바꾸는 소형 언어모델용 데이터와 학습 코드입니다. 마음AI 특강2의 방식(Llama-3.2-1B-Instruct + `<maum_N>` 기능 토큰 + LoRA)을 따릅니다. 배경은 [docs/LLM_LECTURE_PLAN.md](../docs/LLM_LECTURE_PLAN.md)에 정리돼 있습니다.

```
"오늘 검토 안 한 낙상 후보 보여줘"
→ <maum_1>(event_type=1, time_range=2, review_status=1, location=-1)<maum_end>
→ 앱이 저장 기록을 조회해 답변 문장을 만든다 (모델은 숫자·사건을 지어내지 않음)
```

## 제출 파일

**`Sightline_기능호출_데이터셋.xlsx`** 하나에 모두 들어 있습니다. 시트 구성은 마음AI가 준 예시 데이터셋(`[AI Expo] HomeIoT 데이터 시트`, `[SUDA_DATASET] Jeju bus`)과 특강1(데이터 기획)의 양식을 따릅니다.

| 시트 | 내용 |
|---|---|
| 개요 | 프로젝트(7-7 멋쟁이토마토), 데이터 목적, 시트 구성, 작성 방식과 한계 |
| Function Description | 특강1 p4-5 양식. Description(Parameters/Returns), 간접발화 생성여부, LLM Output(single-turn/multi-turn), 모범발화, 슬롯필링, 예상 쿼리 |
| 기획 시트 | Jeju bus 형식. 세부 분류별 핵심·세부·동사 키워드, 어투, 목표·현재 수량, 생성 프롬프트(특강1 p6) |
| 1차 싱글턴 KOR - train | 학습 데이터 `No / 기능명 / LLM Output / Query(국문)`. 오른쪽에 세부 기능, 출처, STT 대체, 캘리브레이션(양자화 보정용 500행) |
| 1차 Parallel - train | 두 명령을 한 문장으로 말한 발화(호출 두 개). 특강2의 `parallel_sheet` |
| 1차 with_space - train | 띄어쓰기 STT 변이. 학습 때 25%만 섞음(특강2 p16) |
| 1차 싱글턴 - eval / Parallel - eval | 평가 데이터(학습과 겹치지 않음) |
| 경계 - eval | 기능 사이가 헷갈리는 문장(실시간 vs 기록, 장면 vs 이유, 조회 vs 삭제·신고·신원) |
| 새 장소 - eval | 학습에 없는 장소 10개. 장소 이름을 그대로 옮기는지 확인 |
| 라벨링 규칙 / 분포 요약 / 검수 결과 | 라벨 기준(특강1 조건 포함), 기능별 수량(400개 기준 충족 여부), 자동 검사 결과 |
| 학습 결과 / 오답 분석 | 학습 전후 비교, `incorrect_results.json` |
| 통합_전체데이터 | 다른 팀(4팀·6팀)이 쓴 한 시트 양식(출력_JSON 포함) |

## 학습 결과 (2026-10-22, Colab T4)

Llama-3.2-1B-Instruct에 LoRA(r=16)를 붙여 학습했습니다. 학습 문장 4,794개(with_space 25% 포함), 2 epoch, 배치 8, 1,200 step, 13분이 걸렸습니다. 학습 전과 후를 같은 평가셋으로 채점했습니다(`results/`). 학습 전 기본 모델에는 기능 설명과 예시를 프롬프트에 넣어 줬습니다.

| 평가셋 | 문장 | 학습 전 정확 일치 | 학습 후 정확 일치 | 학습 후 기능 | 학습 후 인자 |
|---|---|---|---|---|---|
| 평가(eval, 싱글턴+Parallel) | 464 | 0.6% | **96.6%** | 97.6% | 97.1% |
| 경계(헷갈리는 문장) | 62 | 0.0% | **90.3%** | 96.8% | 94.3% |
| 새 장소(학습에 없는 장소) | 90 | 0.0% | **93.3%** | 100% | 97.9% |

- 평가 문장도 학습 문장과 같은 방식으로 작성했습니다. 그래서 실제 사용자 발화보다 점수가 높게 나왔을 수 있습니다. 팀원이 직접 말한 문장으로 다시 평가해야 합니다(특강1: 기능별 20개).
- 8bit·양자화 모델 평가와 보드 지연은 측정하지 않았습니다.

### 오답 분석 (incorrect_results, 28건)과 2차 데이터 방향

| 유형 | 예 | 2차 대처(특강1 p10-11) |
|---|---|---|
| 처음 보는 장소를 비슷한 학습 장소로 바꿈 | 사층 라운지 → `location=사무실` (6건), 사번 카메라 → 사무실 | '사'로 시작하는 장소·층·카메라 번호를 학습 장소에 추가 |
| `<장소> 카메라` 표기가 섞임 | 이층 카메라 → `location=이층` | 라벨 규칙 통일 필요. 학습 데이터에는 '장소만', 경계셋 정답은 '카메라 포함'이라 서로 다름 |
| 사용 안내를 실제 조회로 판단 | 실시간 인원은 어떻게 확인해 → `<maum_0>` | '어떻게 확인해, 어떻게 봐' 같은 방법 질문을 사용 안내에 더 넣기 |
| 범위 밖·신원을 실시간 조회로 판단 | 주식 시장 분위기 어때 → `location=주식 시장` | 장소처럼 보이는 범위 밖 단어 예시 추가 |
| 일괄·삭제를 한 건 변경으로 판단 | 오늘 거 다 확인한 걸로 해 주세요 → `<maum_6>` | '다, 전부, 지워' + 상태 단어 반례 추가 |
| Parallel 두 번째 호출 누락 | 첫 번째 기록 근거 장면 열어 줄래 왜 떴는지도 | 뒤에 덧붙이는 '~도' 형태의 Parallel 추가 |

## 기능 7개

| 토큰 | 기능 | 인자 |
|---|---|---|
| `<maum_0>` | 실시간 상태 | location(장소 문자열/-1), info(1 사람 수 · 2 상황 요약 · 3 연결 상태 · 4 구역 점유 · -1) |
| `<maum_1>` | 감지 기록 조회 | event_type(1 낙상 · 2 장기 체류 · 3 구역 감지 · -1), time_range(1 최근 · 2 오늘 · 3 어제 · 4 지난 한 시간 · 5 이번 주 · -1), review_status(1 검토 전 · 2 조치 완료 · -1), location |
| `<maum_2>` | 근거 장면 열기 | event_ref(1 선택 기록 · 2 최근 · 3~5 목록 첫·두·세 번째) |
| `<maum_3>` | 판단 근거 설명 | event_ref |
| `<maum_4>` | 사용 안내 | 없음 |
| `<maum_5>` | 거절·재질문 | reason(1 범위 밖 · 2 신원 식별 · 3 사고 확정·신고 · 4 삭제·메모·설정·일괄 변경 · 5 의미 불명) |
| `<maum_6>` | 조치 상태 변경 | event_ref, status(1 미확인으로 되돌리기 · 2 확인 중 · 3 처리 완료 · -1 언급 없음 → 앱이 되묻기). 한 건만, 저장 전 앱이 확인 |

3주차 설계안의 함수 4개(`get_live_status`, `list_risk_candidates`, `open_event_evidence`, `get_event_reason`)를 그대로 쓰고, 앱의 `help`와 4주차 문제점 보고서의 안전 경계(신원 확인·자동 신고 금지)를 기능 4·5로, 팀 핵심 기능인 조치 상태 관리를 기능 6으로 추가했습니다. 음성 상태 변경은 한 건씩만 하고 앱이 저장 전에 확인을 받습니다. 명세 원본은 `spec.py`입니다.

## 폴더

| 경로 | 내용 |
|---|---|
| `spec.py` | 기능 명세, 출력 형식 `render()`/`parse()`/`validate()` |
| `raw/agent_*.jsonl` | 기능별 작성 발화(원본) |
| `gen_templates.py` | 장소·기간·검토 상태 조합 보충 문장, 평가 전용 장소 |
| `boundary.py` | 경계 평가셋(사람이 판단 규칙과 함께 작성) |
| `build_dataset.py` | 중복·누수 제거, 학습/평가 분할, with_space·캘리브레이션 생성, 자동 검사 |
| `export_xlsx.py` | 제출용 엑셀 생성 |
| `dataset/*.jsonl` | 학습·평가에 실제로 쓰는 파일 |
| `train_lora.py` / `evaluate.py` | LoRA 학습 / 학습 전후 채점 |
| `adapter/` | 학습된 LoRA 가중치 43MB. LoRA와 새 토큰 8개의 학습량만 들어 있고 기본 모델과 임베딩 복사본은 없음. 불러오기는 `prompting.load_finetuned()` |
| `colab/` | Colab 학습 노트북(`Sightline_LoRA_Colab.ipynb`), 업로드용 zip, zip 생성 스크립트 |
| `results/` | 채점 결과, `incorrect_results.json` |

## 다시 만들기 · 학습하기

```powershell
cd llm
..\.venv\Scripts\python.exe -m pip install peft accelerate openpyxl
# 기본 모델(약 2.5GB, Llama 3.2 Community License). 공식 meta-llama 저장소는 승인이 필요해 같은 가중치의 공개 미러를 받는다
..\.venv\Scripts\python.exe -c "from huggingface_hub import snapshot_download; snapshot_download('unsloth/Llama-3.2-1B-Instruct', local_dir='../models/llama-3.2-1b-instruct', allow_patterns=['*.json','*.safetensors'])"

..\.venv\Scripts\python.exe build_dataset.py      # dataset/*.jsonl + 자동 검사
..\.venv\Scripts\python.exe train_lora.py --epochs 2 --batch 8   # GPU 약 13분(Colab T4), CPU는 3시간 이상
..\.venv\Scripts\python.exe evaluate.py --base     # 학습 전
..\.venv\Scripts\python.exe evaluate.py --adapter adapter
..\.venv\Scripts\python.exe export_xlsx.py         # 엑셀에 결과까지 반영
```

데이터를 고칠 때는 `raw/`나 `boundary.py`를 고친 뒤 `build_dataset.py` → `export_xlsx.py` 순서로 다시 만듭니다. 엑셀을 직접 고치면 다음 빌드 때 덮어써집니다.

### Colab에서 학습하기 (GPU 없는 PC)

1. `colab/Sightline_LoRA_Colab.ipynb`를 Colab에서 열고(파일 → 노트북 업로드), 런타임을 T4 GPU로 둡니다.
2. 「모두 실행」을 누르고, 두 번째 셀에서 `colab/sightline_llm_colab.zip`을 업로드합니다.
3. 마지막 셀이 `sightline_llm_result.zip`(엑셀 + adapter + results)을 내려받습니다.
4. 데이터를 고친 뒤에는 `python colab/make_colab_bundle.py`로 zip을 다시 만듭니다(llm 폴더에서 실행).

## 학습 방식

- 프롬프트는 특강2 p8-11의 템플릿 그대로입니다: `BOS + "Below is the query from the users, please choose the correct function and generate the parameters to call the function. Query: " + 발화 + " Response: "`.
- `<maum_0>`~`<maum_5>`, `<maum_end>`를 특수 토큰으로 추가했습니다(특강2 p6-7). 새 토큰 임베딩은 글자 조각 임베딩의 평균으로 시작해, LoRA와 함께 그 7개 행만 학습합니다(`trainable_token_indices`). 그래서 어댑터가 작습니다.
- LoRA r=16, alpha=32, 대상은 q/k/v/o/gate/up/down 전부입니다. 손실은 assistant 출력에만 겁니다.
- Parallel 출력은 호출 두 개를 이어 붙이므로 `<maum_end>`가 아니라 `<|eot_id|>`에서 생성을 멈춥니다.
- 특강 자료와 다른 점: 학습 응답 뒤에 Function description을 붙이지 않았고(CPU 학습 시간 때문), 8bit 평가 대신 fp32로 평가했습니다.

## 보드(QCS6490/R6490Q)로 가는 다음 단계

학습은 PC/GPU에서 하고, 보드는 학습된 모델을 실행만 합니다.

1. `prompting.load_finetuned("adapter")`로 기본 모델에 어댑터를 병합한 뒤 `model.half().save_pretrained(...)`로 fp16 모델을 저장합니다.
2. 특강 자료대로 GQA→MHA 변환, AIMET PTQ(int8 가중치/int16 활성값)를 합니다. 보정 데이터는 `dataset/calibration.jsonl`을 씁니다.
3. QNN context binary로 변환하고 Genie로 실행합니다. 양자화 후 같은 평가셋으로 다시 채점해 "원본 vs 양자화" 표를 만듭니다.
4. 앱은 출력 문자열을 `spec.parse()`로 읽어 `/api/assistant/query`에 넘깁니다([SUDA_INTEGRATION.md](../docs/SUDA_INTEGRATION.md)).

## 한계

- 문장은 실제 사용자 녹음에서 모은 것이 아닙니다. 팀 규칙에 따라 AI 보조로 초안을 쓰고 자동 검사만 통과했습니다. **사람 검수는 아직 하지 않았습니다.**
- STT 오인식은 띄어쓰기 변이와, 핵심어를 오인식 형태로 바꾼 문장(약 8%)만 넣었습니다. 실제 보드 STT(SenseVoice 등) 출력에서 모은 오인식 문장은 아직 없습니다.
- 보드 변환·양자화·보드 지연은 측정하지 않았습니다.
