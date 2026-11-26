# 낙상 분류기 (자세 시계열)

지금 앱의 낙상 판단은 학습 모델이 아니라 규칙입니다(`app/incidents.py`: 몸통이 수평에 가까운 자세가 2초 이상 이어지면 후보).
여기서는 앱이 이미 뽑고 있는 MediaPipe 자세 좌표 1.5초(10fps × 15프레임)를 보고 **낙상 구간인지 고르는 작은 분류기**를 학습합니다.

- 자세 추정 모델(OpenCV Zoo MediaPipe)은 그대로 두고, 그 위에 분류기를 학습합니다. 자세 모델 가중치는 바꾸지 않습니다
- 양자화는 하지 않습니다
- 아직 `app/live.py`에 연결하지 않았습니다. 실시간 동작은 지금처럼 규칙이 결정합니다

## 데이터

[GMDCSA24](https://github.com/ekramalam/GMDCSA24-A-Dataset-for-Human-Fall-Detection-in-Videos) (MIT, 커밋 `5abac76` 고정)
- 피험자 4명, 영상 160개(낙상 79 · 일상동작 81). 실내에서 **연기한** 낙상이며 실제 사고 영상이 아님
- 영상마다 낙상 구간 시간이 라벨로 있음(`Falling[3.4 to 6]`). 구간의 50% 이상이 낙상이면 양성, 10% 미만이면 음성, 그 사이는 학습에서 뺌
- 앱 예제 영상(`samples/staged-fall.mp4`, `lying-on-bed.mp4`)도 이 데이터셋의 Subject 2 영상

## 모델

`FallNet`: 시간축 1D 합성곱 2층(폭 64) → 최대 풀링 → 로짓 1개. 입력은 프레임당 관절 33개 × (x, y, 가시도) + 몸통 각도 · 직립 · 수평 · 존재 여부.
관절은 구간 첫 골반 중심을 원점으로, 구간의 몸통 길이 중앙값으로 나눠 카메라 거리와 무관하게 하되 넘어지는 아래 방향 움직임은 남깁니다.
학습 시 좌우 반전 · 크기 · 잡음으로 늘립니다.

## 평가

피험자 한 명을 통째로 빼고 나머지 3명으로 학습 → 뺀 사람으로 평가, 4번 반복(leave-one-subject-out). 임계값은 0.5로 미리 고정.
같은 자세 기록에 지금의 규칙도 다시 돌려 영상 단위로 비교합니다(낙상 영상 탐지율, 일상동작 영상 오경보율).
결과는 `model/metrics.json`. 영상이 짧아(3~15초) 규칙의 "2초 이상 누움" 조건에 불리할 수 있다는 점은 감안해야 합니다.

## 실행 (Colab)

노트북 PC에서는 돌리지 않습니다.

1. `python fall/make_colab_bundle.py` → `fall/colab/sightline_fall_colab.zip`
2. Colab에서 `fall/colab/Sightline_낙상분류기_Colab.ipynb` 열고 차례로 실행, 두 번째 셀에서 zip 업로드
3. 받은 `sightline_fall_result.zip`의 `model/`을 `fall/model/`에 풀기

| 파일 | 내용 |
|---|---|
| `gmdcsa24.py` | 데이터 다운로드 · 낙상 구간 라벨 파싱 |
| `extract_poses.py` | 앱의 `pose_engine`으로 10fps 자세 추출 → `data/poses/*.json` |
| `features.py` | 1.5초 구간 특징(학습 · 추론 공용) |
| `train.py` | 교차평가 · 규칙 비교 · 전체 데이터로 최종 학습 → `model/` |
| `infer.py` | `FallClassifier().update(poses, t)` → 낙상 확률 |

테스트: `tests/test_fall_classifier.py` (데이터 없이 도는 빠른 검사)
