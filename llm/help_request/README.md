# 현장 구조 요청 기능 호출 데이터셋

카메라 옆 보드(마음AI SUDA)가 현장에서 들은 한국어 한 문장을 기능 호출 한 줄로 바꾸기 위한 데이터입니다. 기존 관리자 조회 7개 기능(`llm/`)과는 별개이며, 마음AI에 넘길 구조 요청 기능 정의와 예시 문장을 담습니다.

```
"사람이 쓰러졌어요 도와주세요" → <maum_0>(situation=1, who=2)<maum_end>   → 관리자 긴급 알림 + 현장 안내
"괜찮아요 안 오셔도 돼요"       → <maum_1>()<maum_end>                    → 최근 요청에 "현장 취소 요청" 표시
"불 좀 꺼 줘"                   → <maum_2>(reason=1)<maum_end>            → 아무것도 하지 않음
```

## 기능

| 토큰 | 기능 | 인자 |
|---|---|---|
| `<maum_0>` | 구조 요청 | situation(1 넘어짐·추락·쓰러짐 · 2 다침·출혈·통증 · 3 끼임·갇힘·깔림 · 4 화재·연기·가스 · 5 호흡·의식 이상·가슴 통증·경련 · -1 언급 없음), who(1 본인 · 2 다른 사람 · -1 알 수 없음) |
| `<maum_1>` | 요청 취소 | 없음. 알림을 지우지 않고 판단은 관리자가 함 |
| `<maum_2>` | 해당 없음 | reason(1 일상·작업 대화 · 2 노래·방송·영상 · 3 과장·농담·연습·훈련 · 4 지난 일·가정·남 이야기 · 5 위급하지 않은 도움 요청) |

장소는 인자로 받지 않습니다. 마이크가 달린 카메라 위치를 서버가 붙입니다. 명세 원본은 `spec.py`입니다.

## 만들기 (GPU 필요 없음, 몇 초)

```powershell
cd llm
python help_request/build_dataset.py     # dataset/*.jsonl + checks.json (자동 검사)
python help_request/export_xlsx.py       # Sightline_구조요청_데이터셋.xlsx (마음AI 전달용)
python help_request/make_colab_bundle.py # Colab 노트북 + 업로드 zip
```

문장을 고칠 때는 `build_dataset.py` 위쪽 목록(CLAUSES, CORES, CANCEL_*, NOT_EMERGENCY, BOUNDARY)을 고친 뒤 다시 만듭니다. 엑셀을 직접 고치면 다음 빌드 때 덮어써집니다.

| 파일 | 내용 |
|---|---|
| `dataset/train.jsonl` | 학습. 상황 문구 + 외침·장소·재촉 말 조합, 반말 변형, STT 오인식 대체 |
| `dataset/eval.jsonl` | 평가. 학습에 쓰지 않은 상황 문구·외침·취소 문구로만 만듦 |
| `dataset/boundary.jsonl` | 경계 평가 30개. 사람이 정답을 정한 헷갈리는 쌍(불이야 / 불 좀 꺼 줘 등) |
| `dataset/with_space.jsonl` | 띄어쓰기 STT 변이. 학습 때 25%만 섞음 |
| `dataset/calibration.jsonl` | 양자화 보정용 500문장 |
| `dataset/recording.jsonl` | 팀원 5명 × 28 = 140문장 녹음 목록(평가·경계셋에서 고름) |

## 학습 · 병합해서 마음AI에 제출하기 (Colab GPU)

마음AI가 팀 모델을 양자화하려면 LoRA 어댑터가 아니라 **원본 모델에 병합한 모델**이 필요합니다(2026-11-11 안내). 노트북이 학습부터 병합까지 합니다. 노트북 PC에서는 돌리지 않습니다.

1. `help_request/colab/Sightline_구조요청_LoRA_Colab.ipynb`를 Colab에서 엽니다(파일 → 노트북 업로드).
2. 런타임 → 런타임 유형 변경 → T4 GPU.
3. 셀을 위에서부터 실행하고, 두 번째 셀에서 `help_request/colab/sightline_help_colab.zip`을 올립니다.
4. 병합 셀이 `merge_lora.py`로 `help_request/merged/`(bfloat16 safetensors 약 2.5GB + 토크나이저 + `MODEL_INFO.md`)를 만들고, `evaluate.py --model merged`로 다시 채점합니다. 어댑터와 점수가 같아야 합니다.
5. 공유드라이브 셀이 병합본을 구글 드라이브로 복사합니다. `UPLOAD_DIR`을 업로드 폴더로 바꿔서 실행합니다.
6. 마지막 셀이 `sightline_help_result.zip`(엑셀 + LoRA + 채점 결과)을 내려받습니다. 엑셀에 「학습 결과」 시트가 추가됩니다.

2026-11-11 Colab T4 결과: 학습 2,523문장(with_space 25% 포함) · 2 epoch · 6.7분. 평가 442문장 정확 일치 78.7%(기능 98.4%, 인자 86.0%), 경계 30문장 86.7%. 학습 전 기본 모델은 6.1% / 10.0%. 병합본 점수는 어댑터와 같습니다. 오답은 대부분 인자입니다(본인 ↔ 다른 사람, "일어날 수가 없어요"의 넘어짐 ↔ 호흡·의식).

학습·평가 스크립트는 기존 `llm/train_lora.py`, `llm/evaluate.py`를 그대로 쓰고, 환경 변수 `SIGHTLINE_TASK=help_request`로 이 폴더의 명세와 데이터를 고릅니다.

## 한계

- 실제 현장 녹음에서 모은 문장이 아닙니다. 조합으로 생성했고 자동 검사만 통과했으며 사람 검수는 아직입니다.
- 녹음 목록 140문장으로 실제 발화와 STT 결과(Whisper, SUDA)를 모아 오인식 형태와 반례를 보강해야 합니다.
- 마음AI 제출 형식: 병합 모델 + 학습 데이터(CSV 또는 JSON). `dataset/*.jsonl`을 JSON 배열로 바꿔 함께 냅니다.
