# 공개 테스트 이미지

`street.jpg`는 Ultralytics 공식 예제의 `bus.jpg`를 내려받은 파일입니다.

- 원본: https://github.com/ultralytics/assets/releases/download/v0.0.0/bus.jpg
- 제공 문서: https://docs.ultralytics.com/

모델 실행을 검증하기 위한 거리 사진입니다. 실제 시설 CCTV, 위험 사건, 사용자 촬영 영상이 아닙니다. 사진 속 개인을 식별하는 기능은 구현하지 않았습니다.

`activity.mp4`는 공식 Transformers VideoMAE 문서에서 사용하는 약 10초짜리 실제 행동 영상입니다.

- 원본: https://huggingface.co/datasets/nielsr/video-demo/resolve/main/eating_spaghetti.mp4
- 설명: https://huggingface.co/docs/transformers/v4.27.0/model_doc/videomae

이 파일은 모델 실행 확인용 예제이며 실제 시설 사고를 촬영한 자료가 아닙니다. 상업용 CCTV 학습 데이터로 수집한 자료가 아닙니다.

## 사건 후보 검사 예제

`staged-fall.mp4`와 `lying-on-bed.mp4`는 GMDCSA24 원저자가 공개한 Subject 2의 Fall/01.mp4와 ADL/03.mp4입니다. 실제 사람이 낙상·일상동작을 **연기한 영상**이며 실제 사고 영상이 아닙니다. 화면에서도 예제임을 표시합니다.

원저자 저장소 및 MIT 라이선스: https://github.com/ekramalam/GMDCSA24-A-Dataset-for-Human-Fall-Detection-in-Videos
원저자 논문: https://pmc.ncbi.nlm.nih.gov/articles/PMC11416611/
낙상: https://raw.githubusercontent.com/ekramalam/GMDCSA24-A-Dataset-for-Human-Fall-Detection-in-Videos/master/Subject%202/Fall/01.mp4
일상: https://raw.githubusercontent.com/ekramalam/GMDCSA24-A-Dataset-for-Human-Fall-Detection-in-Videos/master/Subject%202/ADL/03.mp4

이 두 사례의 감지 성공·실패는 전체 현장 정확도 검증이 아닙니다. 실제 카메라 위치·각도·조명과 다양한 일상동작으로 추가 평가가 필요합니다.

## 브라우저 실시간 재생 검사 (2026-09-10)

`walking-people-original.avi`는 OpenCV 공식 배포 예제 `vtest.avi`입니다. `walking-people.mp4`는 그 영상의 앞 30초를 H.264로 변환한 브라우저 검사용 파일입니다. 프레임 내용·재생 속도는 변경하지 않았습니다.

- 배포 원본: https://raw.githubusercontent.com/opencv/opencv/master/samples/data/vtest.avi
- 공식 사용 문서: https://docs.opencv.org/4.13.0/d1/dc5/tutorial_background_subtraction.html
- 원본: 768 × 576, 10 FPS, 79.5초, msmpeg4
- 변환본: 768 × 576, 10 FPS, 30초, H.264
- 공개 보행자 예제이며 이 시설에서 촬영한 CCTV가 아닙니다. 실제 촬영자의 원출처는 별도로 확인하지 않았습니다.
