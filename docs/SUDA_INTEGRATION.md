# SUDA 연결을 위한 앱 조회 인터페이스

현재 음성 엔진은 Whisper base와 Windows Heami입니다. 이 문서는 향후 SUDA SDK가 제공될 때 연결할 **Sightline 쪽 조회 인터페이스**입니다. 마음AI가 제공하는 SDK 사양을 재현한 것이 아니며, SUDA 연결·호환성·QCS6490 실행을 검증하지 않았습니다.

## 연결 위치

1. SUDA의 음성 인식 결과 또는 도구 호출을 받습니다.
2. 그 결과를 아래 `POST /api/assistant/query`에 전달합니다.
3. `answer`를 SUDA의 음성 출력에 전달하고 `records`를 화면에 표시합니다.
4. 앱은 실제 최신 프레임이나 로컬 DB만 조회합니다. 모델이 만든 사건 이름·인원 수를 저장 사실로 취급하지 않습니다.

서버 기본 주소: `http://127.0.0.1:8765`.
현재 API는 같은 PC의 로컬 사용을 위한 것입니다. 보드나 외부 기기 연결 시에는 별도 인증·전송 구조가 필요합니다.

## 질문 텍스트

```http
POST /api/assistant/query
Content-Type: application/json

{"question":"오늘 낙상 후보 보여줘"}
```

실시간 세션에 질문할 때는 `/api/live/sessions`로 받은 `id`를 `session_id`로 함께 보냅니다. 최근 프레임이 없거나 너무 오래됐으면 최신 영상을 확인할 수 없다고 답합니다.

## 명시적 도구 호출

도구 정의는 `GET /api/assistant/tools`로 조회합니다. 현재 앱 도구 이름은 `query_monitoring`입니다. 연결 어댑터는 이 도구 인자를 HTTP 요청으로 바꿉니다.

```json
{"intent":"pending","location":"1층"}
```

지원 intent:

- `scene`: 최신 탐지 결과의 한국어 요약
- `people`: 최신 화면의 탐지 인원·구역 내 인원
- `pending`: 검토·조치가 완료되지 않은 감지 기록
- `recent`: 최근 감지 기록
- `fall`: 저장된 낙상 후보
- `presence`: 저장된 장기 체류 후보
- `today`: 한국 시각 오늘의 감지 기록
- `help`: 지원 질문 안내

`question`에 “오늘”이 들어 있으면 낙상·체류·미처리 조회에도 오늘 필터를 적용합니다. `location`은 장소 이름 일부를 대소문자 구분 없이 조회합니다.

응답의 `answer`는 한국어 문장, `records`는 최대 5개 관련 기록, `total`은 해당 조건의 전체 건수입니다. 각 기록은 ID·장소·시각·검토 상태·종류·영상 재생 여부를 포함합니다. `generated:false`는 데이터 조회 규칙으로 답했다는 뜻입니다.

이 인터페이스에는 삭제·완료 처리 같은 변경 작업이 없습니다. 후속 SDK의 인증·메시지 구조·오디오 형식·Function Call 규격을 받은 다음 실제 어댑터를 구현하고 검증해야 합니다.
