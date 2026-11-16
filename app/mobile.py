"""Local mobile bridge: one camera, the existing detector, and durable review records.

Sample IDs resolve only to bundled staged videos. RTSP URLs are explicitly registered
by the user; they never become filesystem paths. This is not a remote push service.
"""
import json
import math
import threading
import time
import uuid
from pathlib import Path
from urllib.parse import urlsplit

import cv2
from fastapi import APIRouter, HTTPException, Response
from pydantic import BaseModel, Field, field_validator

from .live import LiveConfig, live
from .model import ROOT
from .detector import detector
from .pose import pose_engine

SAMPLES = {
    "demo-fall": {"name": "낙상 시연 카메라", "location": "공개 재연 영상", "file": "staged-fall.mp4"},
    "demo-normal": {"name": "일상동작 시연 카메라", "location": "공개 재연 영상", "file": "lying-on-bed.mp4"},
}


def validate_rtsp(value):
    value = value.strip()
    if not value or len(value) > 2048 or any(c.isspace() or ord(c) < 32 for c in value):
        raise ValueError("공백 없는 RTSP 카메라 주소를 입력해 주세요.")
    try:
        parsed = urlsplit(value)
        if parsed.scheme not in {"rtsp", "rtsps"} or not parsed.hostname or parsed.fragment:
            raise ValueError()
        if parsed.port is not None and not 1 <= parsed.port <= 65535:
            raise ValueError()
    except ValueError as exc:
        raise ValueError("rtsp:// 또는 rtsps://로 시작하는 카메라 주소를 입력해 주세요.") from exc
    return value


class CameraInput(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    location: str = Field(min_length=1, max_length=80)
    kind: str = "rtsp"
    source: str

    @field_validator("name", "location")
    @classmethod
    def clean_label(cls, value):
        if not value.strip():
            raise ValueError("이름과 장소를 입력해 주세요.")
        return value.strip()

    @field_validator("kind")
    @classmethod
    def rtsp_only(cls, value):
        if value != "rtsp":
            raise ValueError("등록할 수 있는 입력은 RTSP 카메라입니다.")
        return value

    @field_validator("source")
    @classmethod
    def valid_source(cls, value):
        return validate_rtsp(value)


def sample_path(camera, root=ROOT):
    entry = SAMPLES.get(camera["id"])
    if camera.get("kind") != "sample" or not entry:
        raise HTTPException(400, "등록된 시연 영상만 재생할 수 있습니다.")
    folder = (Path(root) / "samples").resolve()
    path = (folder / entry["file"]).resolve()
    if path.parent != folder or not path.is_file():
        raise HTTPException(404, "시연 영상이 설치되어 있지 않습니다.")
    return path


def open_capture(camera, root):
    if camera["kind"] == "sample":
        cap = cv2.VideoCapture(str(sample_path(camera, root)))
    else:
        source = validate_rtsp(camera["source"])
        # FFmpeg implements these at open time; fail explicitly if unavailable.
        cap = cv2.VideoCapture(source, cv2.CAP_FFMPEG, [
            cv2.CAP_PROP_OPEN_TIMEOUT_MSEC, 10000,
            cv2.CAP_PROP_READ_TIMEOUT_MSEC, 2000,
        ])
    if not cap.isOpened():
        cap.release()
        raise HTTPException(503, "영상을 연결할 수 없습니다. 카메라 주소와 네트워크를 확인해 주세요.")
    return cap


class MobileBridge:
    def __init__(self, save_event, root=ROOT, manager=live, capture_factory=open_capture, warmup=True):
        self.root = Path(root)
        self.path = self.root / "data" / "mobile-cameras.json"
        self.manager = manager
        self.save_event = save_event
        self.capture_factory = capture_factory
        self.warmup = warmup
        self.lock = threading.RLock()
        self.lifecycle = threading.RLock()
        self.analysis_lock = threading.RLock()
        self.worker = None
        self.cancel = threading.Event()
        self.jpeg = None
        self.state = self._empty_state()

    @staticmethod
    def _empty_state():
        return dict(camera_id=None, session_id=None, running=False, paused=False,
                    ended=False, error=None, frame_seq=0, source_time=0.0, result=None)

    def _registered(self):
        if not self.path.is_file():
            return []
        try:
            values = json.loads(self.path.read_text(encoding="utf-8"))
            if not isinstance(values, list):
                raise ValueError()
            result = []
            for item in values:
                validated = CameraInput.model_validate(item).model_dump()
                camera_id = item.get("id", "")
                if not isinstance(camera_id, str) or not camera_id.startswith("camera-"):
                    raise ValueError()
                result.append({"id": camera_id, **validated})
            return result
        except (ValueError, TypeError, KeyError) as exc:
            raise HTTPException(500, "카메라 등록 파일을 읽을 수 없습니다.") from exc

    def _write(self, cameras):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temp = self.path.with_suffix(".tmp")
        temp.write_text(json.dumps(cameras, ensure_ascii=False, indent=2), encoding="utf-8")
        temp.replace(self.path)

    def cameras(self):
        with self.lock:
            cameras = [dict(id=key, name=value["name"], location=value["location"],
                            kind="sample", source="fall" if key == "demo-fall" else "normal")
                       for key, value in SAMPLES.items()] + self._registered()
            for camera in cameras:
                camera["status"] = "idle"
                if camera["id"] == self.state["camera_id"]:
                    if self.state["error"]:
                        camera.update(status="error", error=self.state["error"])
                    elif self.state["running"]:
                        camera["status"] = "paused" if self.state["paused"] else "live"
            return {"items": cameras}

    def register(self, body):
        with self.lock:
            cameras = self._registered()
            if len(cameras) >= 50:
                raise HTTPException(400, "카메라는 최대 50개까지 등록할 수 있습니다.")
            item = {"id": "camera-" + uuid.uuid4().hex, **body.model_dump()}
            cameras.append(item)
            self._write(cameras)
            return {**item, "status": "idle"}

    def delete(self, camera_id):
        if camera_id in SAMPLES:
            raise HTTPException(400, "기본 시연 카메라는 삭제할 수 없습니다.")
        with self.lifecycle:
            if self.snapshot()["camera_id"] == camera_id:
                self.stop()
            with self.lock:
                cameras = self._registered()
                remaining = [c for c in cameras if c["id"] != camera_id]
                if len(cameras) == len(remaining):
                    raise HTTPException(404, "카메라를 찾을 수 없습니다.")
                self._write(remaining)
        return {"deleted": True}

    def snapshot(self):
        with self.lock:
            return dict(self.state)

    def start(self, camera_id, options):
        with self.lifecycle:
            camera = next((c for c in self.cameras()["items"] if c["id"] == camera_id), None)
            if not camera:
                raise HTTPException(404, "카메라를 찾을 수 없습니다.")
            if camera["kind"] == "sample":
                sample_path(camera, self.root)
            self.stop()
            config = LiveConfig.model_validate({**options.model_dump(),
                "source": "file" if camera["kind"] == "sample" else "camera", "location": camera["location"]})
            # Existing browser sessions return a visible conflict instead of being stopped.
            session = self.manager.start(config)
            cancel = threading.Event()
            with self.lock:
                self.cancel = cancel
                self.jpeg = None
                self.state = {**self._empty_state(), "camera_id": camera_id,
                              "session_id": session["id"], "running": True}
                self.worker = threading.Thread(target=self._run, args=(camera, session["id"], config, cancel),
                                               name="mobile-camera", daemon=True)
                self.worker.start()
                return dict(self.state)

    def stop(self):
        with self.lifecycle:
            with self.lock:
                self.cancel.set()
                worker = self.worker
                session_id = self.state["session_id"]
                self.state.update(running=False, paused=False)
            # Stop only our session; never stop a browser session by passing None.
            if session_id:
                self.manager.stop(session_id)
            if worker and worker is not threading.current_thread():
                worker.join(timeout=4)
                if worker.is_alive():
                    raise HTTPException(503, "이전 영상 연결을 정리 중입니다. 잠시 후 다시 시작해 주세요.")
            with self.lock:
                self.worker = None
                return dict(self.state)

    def pause(self, value=True):
        with self.analysis_lock:
            with self.lock:
                if not self.state["running"]:
                    raise HTTPException(409, "실행 중인 카메라가 없습니다.")
                sid = self.state["session_id"]
                self.state.update(paused=value, result=None)
            # Clear temporal evidence across every pause/resume boundary.
            with self.manager.lock:
                session = self.manager.get(sid)
                session["rule"].reset()
                session["tracker"].reset()
                session["frames"].clear()
                session["snapshot"] = None
                session["source_time"] = None
            return self.snapshot()

    def _run(self, camera, sid, config, cancel):
        cap = None
        reader = None
        ended = False
        error = None
        # A continuous RTSP reader discards old frames while inference is busy.
        capture_lock = threading.Lock()
        capture_state = {"frame": None, "time": 0.0, "serial": 0, "error": None}
        try:
            if self.warmup:
                detector.load()
                if config.detect_falls or config.detect_presence:
                    pose_engine.load()
            if cancel.is_set():
                return
            cap = self.capture_factory(camera, self.root)
            origin = time.monotonic()
            fps = cap.get(cv2.CAP_PROP_FPS) if camera["kind"] == "sample" else 0
            count = cap.get(cv2.CAP_PROP_FRAME_COUNT) if camera["kind"] == "sample" else 0
            if camera["kind"] == "sample" and (not math.isfinite(fps) or fps <= 0 or not math.isfinite(count) or count <= 0):
                raise HTTPException(422, "시연 영상의 재생 정보를 읽을 수 없습니다.")
            if camera["kind"] == "rtsp":
                def read_latest():
                    while not cancel.is_set():
                        ok, frame = cap.read()
                        if not ok:
                            with capture_lock:
                                capture_state["error"] = "카메라 연결이 끊겼습니다. 주소와 네트워크를 확인해 주세요."
                            return
                        with capture_lock:
                            capture_state.update(frame=frame, time=time.monotonic() - origin,
                                                 serial=capture_state["serial"] + 1)
                reader = threading.Thread(target=read_latest, name="mobile-rtsp", daemon=True)
                reader.start()
            seq = 0
            last_serial = -1
            events = []
            event_ack = ""
            while not cancel.is_set():
                tick = time.monotonic()
                with self.manager.lock:
                    self.manager.get(sid)["last_seen"] = tick
                if camera["kind"] == "sample":
                    index = int((tick - origin) * fps)
                    if index >= count:
                        ended = True
                        break
                    cap.set(cv2.CAP_PROP_POS_FRAMES, index)
                    ok, frame = cap.read()
                    if not ok:
                        ended = True
                        break
                    source_time = index / fps
                else:
                    with capture_lock:
                        if capture_state["error"]:
                            raise HTTPException(503, capture_state["error"])
                        frame = capture_state["frame"]
                        source_time = capture_state["time"]
                        serial = capture_state["serial"]
                    if frame is None or serial == last_serial:
                        cancel.wait(.05)
                        continue
                    last_serial = serial
                h, w = frame.shape[:2]
                scale = min(1.0, 640 / max(h, w))
                if scale < 1:
                    frame = cv2.resize(frame, (round(w * scale), round(h * scale)), interpolation=cv2.INTER_AREA)
                ok, encoded = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 82])
                if not ok:
                    raise HTTPException(500, "영상 장면을 준비하지 못했습니다.")
                raw = encoded.tobytes()
                seq += 1
                with self.lock:
                    self.jpeg = raw
                    self.state.update(frame_seq=seq, source_time=round(source_time, 3))
                with self.analysis_lock:
                    with self.lock:
                        paused = self.state["paused"]
                    if not paused and not cancel.is_set():
                        result = self.manager.process(sid, raw, seq, source_time, self.save_event, event_ack)
                        for event in result.get("events", []):
                            if not any(existing["id"] == event["id"] for existing in events):
                                events.append(event)
                            event_ack = event["id"]
                        result["events"] = events[-100:]
                        with self.lock:
                            if not cancel.is_set():
                                self.state["result"] = result
                cancel.wait(max(0, .2 - (time.monotonic() - tick)))
        except HTTPException as exc:
            if not cancel.is_set():
                error = str(exc.detail)
        except Exception:
            if not cancel.is_set():
                error = "영상 분석에 실패했습니다. 모델 설치와 카메라 연결을 확인해 주세요."
        finally:
            cancel.set()
            if reader:
                reader.join(timeout=3)
            if cap is not None:
                # FFmpeg reads have a 2 s timeout; do not release concurrently.
                if not reader or not reader.is_alive():
                    cap.release()
            self.manager.stop(sid)
            with self.lock:
                if self.cancel is cancel:
                    self.state.update(running=False, paused=False, ended=ended, error=error)


def create_mobile_router(save_event):
    bridge = MobileBridge(save_event)
    router = APIRouter(prefix="/api/mobile", tags=["mobile"])

    @router.get("/cameras")
    def cameras():
        return bridge.cameras()

    @router.post("/cameras")
    def register_camera(body: CameraInput):
        return bridge.register(body)

    @router.delete("/cameras/{camera_id}")
    def delete_camera(camera_id: str):
        return bridge.delete(camera_id)

    @router.post("/cameras/{camera_id}/start")
    def start_camera(camera_id: str, options: LiveConfig):
        return bridge.start(camera_id, options)

    @router.get("/state")
    def state():
        return bridge.snapshot()

    @router.get("/frame.jpg")
    def frame():
        with bridge.lock:
            if not bridge.jpeg:
                raise HTTPException(404, "새 장면을 기다리고 있습니다.")
            return Response(bridge.jpeg, media_type="image/jpeg", headers={"Cache-Control": "no-store"})

    @router.post("/pause")
    def pause():
        return bridge.pause()

    @router.post("/resume")
    def resume():
        return bridge.pause(False)

    @router.post("/stop")
    def stop():
        return bridge.stop()

    return router, bridge
