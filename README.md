# Sightline AI

## 팀 소개

한성대학교 산학협력프로젝트 **7분반 7팀 멋쟁이토마토**입니다.

| 이름 | 담당 |
|---|---|
| 진성원 | 프론트엔드 |
| 허현 | 프론트엔드 |
| 홍주영 | 백엔드 |
| 조윤지 | 팀장, 프로젝트 관리, 백엔드 |
| 유상완 | 백엔드 |

## 프로젝트 소개

**Sightline**은 시설 관리자가 영상에서 생성된 낙상·장기 체류 등의 감지 후보와
근거 장면을 확인하고, 조치 상태와 메모를 기록하는 관제 프로젝트입니다.
모바일 앱, 공개 API와 웹 화면, 영상·음성 AI 서비스를 나누어 관리합니다.
현장 음성 구조 요청의 보드 시연과 학습 자료는 개발문서에 정리했습니다.
AI 결과는 관리자가 확인할 후보 정보로 제공합니다.

| 저장소 | 역할 |
|---|---|
| [api](https://github.com/hs-sightline/api) | Spring Boot 공개 API, 웹 화면, 개발문서 6종 |
| [ai](https://github.com/hs-sightline/ai) | FastAPI 영상·자세·음성 분석, 기능 호출 학습 자료 |
| [mobile](https://github.com/hs-sightline/mobile) | React Native·Expo Android 관제 앱 |

## 최종 제출 문서와 버전

- [개발문서 6종 목록](https://github.com/hs-sightline/api/tree/main/docs/final)
- 제출 브랜치: `main`
- 제출 태그: `final-submission-2026-v2`
- 문서의 시험 환경과 현재 소스 구성 차이는 [문서 기준 안내](https://github.com/hs-sightline/api/tree/main/docs/final#문서와-소스의-기준)를 확인하세요.

> 기존 `Seongwon20/sightline`에서 AI 영역을 분리했으며, 원본의 AI 변경 사항을
> 이 저장소에 이어서 반영합니다.

Sightline의 영상·자세·음성 추론을 실행하는 내부 AI 서비스입니다. 기본 포트는
`8770`이며, 모바일 앱은 이 서비스에 직접 접속하지 않고 `sightline-api`를 통해
요청합니다.

## 포함 기능

- NanoDet 객체 감지
- MediaPipe Pose 자세 추정
- 낙상·장기 체류 후보 규칙
- SmolVLM2 장면 설명
- Whisper 음성 인식
- 영한 번역 및 로컬 음성 출력
- 한국어 음성 명령을 기능 호출로 변환하는 Llama 3.2 LoRA 학습·평가 자산
- 기존 실시간 관제 API

현재 첫 분리 단계에서는 기존 기록·카메라 호환 API도 함께 유지합니다. 다음 단계에서
사용자·시설·사건 기록 저장 책임은 `sightline-api`로 이전할 예정입니다.

## 설치 및 실행

Python 3.12가 필요합니다. 모델 파일은 Git에 포함하지 않습니다.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install torch==2.8.0 torchvision==0.23.0
python -m pip install -r requirements.txt --no-build-isolation
python scripts/download_detector.py
python scripts/download_incidents.py
python launch.py
```

전체 장면 설명·음성 기능까지 사용하려면 나머지 다운로드 스크립트도 실행합니다.

```bash
python scripts/download_speech.py
python scripts/download_model.py
python scripts/download_translation.py
python scripts/download_llm.py   # sLLM 기본 모델(Llama-3.2-1B-Instruct, 약 2.5GB)
```

기본 모델과 샘플 영상은 대용량이므로 저장소에 커밋하지 않습니다. `llm/adapter/`의
LoRA 어댑터만 재현 가능한 학습 결과로 포함합니다. 자세한 내용은
[`llm/README.md`](llm/README.md)를 참고하세요.

음성 질의(`/api/assistant/query`)는 기본적으로 규칙으로 답합니다. 학습한 sLLM으로 기능 호출을
고르게 하려면 `scripts/download_llm.py`로 기본 모델을 `models/llama-3.2-1b-instruct`에 받은 뒤 `SIGHTLINE_LLM=1`로
서버를 실행하세요. 모델이 없거나 출력 형식이 깨지면 규칙 처리로 돌아갑니다. 상태는
`GET /api/assistant/llm`으로 확인합니다.

## 테스트

```bash
python -m unittest discover -s tests -q
```
