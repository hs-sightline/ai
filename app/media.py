import math
from pathlib import Path
import cv2
from PIL import Image, ImageOps, UnidentifiedImageError

IMAGE_TYPES = {".jpg", ".jpeg", ".png", ".webp"}
VIDEO_TYPES = {".mp4", ".mov", ".webm", ".avi", ".mkv"}
MAX_BYTES = 100 * 1024 * 1024
MAX_SECONDS = 120
Image.MAX_IMAGE_PIXELS = 24_000_000


def sample_media(path: Path, output: Path, count=4):
    output.mkdir(parents=True, exist_ok=True)
    frames, duration = [], 0.0
    if path.suffix.lower() in IMAGE_TYPES:
        try:
            with Image.open(path) as source:
                if source.width * source.height > Image.MAX_IMAGE_PIXELS:
                    raise ValueError("이미지는 최대 2,400만 화소까지 지원합니다.")
                frames = [(0.0, ImageOps.exif_transpose(source).convert("RGB"))]
        except (UnidentifiedImageError, OSError, Image.DecompressionBombError) as exc:
            raise ValueError("이미지 파일을 읽을 수 없습니다.") from exc
        kind = "image"
    elif path.suffix.lower() in VIDEO_TYPES:
        cap = cv2.VideoCapture(str(path))
        try:
            fps = cap.get(cv2.CAP_PROP_FPS)
            total = cap.get(cv2.CAP_PROP_FRAME_COUNT)
            if not cap.isOpened() or not math.isfinite(fps) or fps <= 0 or not math.isfinite(total) or total <= 0:
                raise ValueError("영상 정보를 읽을 수 없습니다. MP4(H.264) 파일을 권장합니다.")
            duration = total / fps
            if duration > MAX_SECONDS:
                raise ValueError("2분 이하의 짧은 영상을 올려 주세요.")
            if cap.get(cv2.CAP_PROP_FRAME_WIDTH) * cap.get(cv2.CAP_PROP_FRAME_HEIGHT) > 16_000_000:
                raise ValueError("영상은 4K 이하 해상도로 올려 주세요.")
            indices = sorted(set(round(i * (int(total) - 1) / max(count - 1, 1)) for i in range(count)))
            for index in indices:
                if not cap.set(cv2.CAP_PROP_POS_FRAMES, index):
                    raise ValueError("이 영상은 장면 탐색을 지원하지 않습니다. MP4(H.264)로 변환해 주세요.")
                ok, raw = cap.read()
                if not ok:
                    continue
                decoded_index = cap.get(cv2.CAP_PROP_POS_FRAMES) - 1
                if not math.isfinite(decoded_index) or abs(decoded_index - index) > 1:
                    raise ValueError("장면의 시간 정보를 확인할 수 없습니다. MP4(H.264)로 변환해 주세요.")
                frames.append((round(decoded_index / fps, 2), Image.fromarray(cv2.cvtColor(raw, cv2.COLOR_BGR2RGB))))
            if not frames:
                raise ValueError("영상에서 장면을 추출하지 못했습니다.")
            kind = "video"
        finally:
            cap.release()
    else:
        raise ValueError("JPG, PNG, WEBP 이미지 또는 MP4, MOV, WEBM, AVI, MKV 영상을 올려 주세요.")
    samples = []
    for i, (timestamp, frame) in enumerate(frames):
        frame.thumbnail((1280, 1280))
        target = output / f"frame-{i}.jpg"
        frame.save(target, quality=88)
        samples.append({"timestamp": timestamp, "name": target.name})
    return {"kind": kind, "duration": round(duration, 2), "frames": samples}
