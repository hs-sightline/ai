# OpenCV Zoo NanoDet

`nanodet.py` is the unmodified wrapper from OpenCV Zoo, downloaded on 2026-09-10.
Source: https://github.com/opencv/opencv_zoo/tree/main/models/object_detection_nanodet
License: Apache-2.0 (included as `NANODET-LICENSE`).
Model: `object_detection_nanodet_2022nov.onnx`, NanoDet-m-plus-1.5x, 416 x 416, COCO 80 classes.
The model is downloaded separately into `models/nanodet/nanodet.onnx` by `scripts/download_detector.py`.
SHA-256: `4b82da9944b88577175ee23a459dce2e26e6e4be573def65b1055dc2d9720186`.

The Sightline adapter in `app/detector.py` performs the official RGB letterbox preprocessing,
converts boxes back to normalized original-frame coordinates, and adds display labels.

## 자세 모델 추가

`mp_persondet.py`, `mp_pose.py`는 OpenCV Zoo의 Apache-2.0 코드입니다. 라이선스는 `POSE-LICENSE`에 포함합니다.
- https://github.com/opencv/opencv_zoo/tree/main/models/person_detection_mediapipe
- https://github.com/opencv/opencv_zoo/tree/main/models/pose_estimation_mediapipe

로컬 수정: person detector의 `NMSBoxes`에 xyxy가 아닌 xywh 사각형을 전달하도록 수정했습니다. `app/pose.py`는 원본 좌표의 관절을 정규화하고 중복 자세를 줄이며, 시간 추적과 사건 후보 규칙은 `app/incidents.py`에서 별도로 처리합니다. 공개 모델 자체는 낙상 분류를 출력하지 않습니다.

Pose SHA256: `9d89c599319a18fb7d2e28451a883476164543182bafca5f09eb2cf767ed2f3f`
Person SHA256: `47fd5599d6fa17608f03e0eb0ae230baa6e597d7e8a2c8199fe00abea55a701f`
Whisper 고정 리비전과 파일 SHA256는 `models/whisper-base/download-complete.json` 및 `scripts/download_speech.py`에 기록했습니다.
