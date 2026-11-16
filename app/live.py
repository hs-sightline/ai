"""Latest-frame detection and area occupancy; no identity tracking or danger classifier."""
import io
import json
import threading
import time
import uuid
from collections import deque
from datetime import datetime, timezone

import cv2
import numpy as np
from fastapi import HTTPException
from PIL import Image, UnidentifiedImageError
from pydantic import BaseModel, Field, model_validator

from .detector import detector
from .pose import pose_engine, merge_people
from .incidents import IncidentTracker
from .model import ROOT

TRACE_DIR = ROOT / "data" / "logs"


def write_trace(row):
    """Append one frame's pose/rule trace so field tests can be explained afterwards."""
    try:
        TRACE_DIR.mkdir(parents=True, exist_ok=True)
        path = TRACE_DIR / f"live-frames-{row['at'][:10]}.jsonl"
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    except OSError:
        pass


# A fall record gets one more photo this long after detection, so a reviewer can see whether the person got up.
FOLLOWUP_SECONDS = 5.0


def followup_status(track_id, poses, people):
    pose = next((p for p in poses if p.get("track_id") == track_id), None)
    if pose is None:
        if people:
            return "화면에 사람이 있지만 같은 사람인지 확인하지 못했습니다."
        return "사람이 보이지 않습니다."
    features = pose["features"]
    if features["horizontal"]:
        return "여전히 바닥에 누운 자세입니다."
    if features["upright"]:
        return "상체를 세운 자세입니다."
    return "자세가 바뀌는 중입니다."


def attach_followup(item, frame):
    """Add the after-detection photo (or note its absence); never let this break live analysis."""
    try:
        item["save_event"]({"followup_for": item["record_id"], "frame": frame})
    except Exception:
        pass


class LiveConfig(BaseModel):
    source: str = "camera"
    location: str = Field(default="1층 공용 통로", max_length=80)
    roi: list[float] = Field(default_factory=lambda: [0.0, 0.0, 1.0, 1.0], min_length=4, max_length=4)
    dwell_seconds: float = Field(default=2, ge=1, le=30, allow_inf_nan=False)
    min_people: int = Field(default=1, ge=1, le=20)
    detect_falls: bool = True
    detect_presence: bool = True
    presence_seconds: float = Field(default=15, ge=5, le=120, allow_inf_nan=False)
    # Off by default: in shared corridors every passer-by would become a record and bury real candidates.
    record_zone: bool = False

    @model_validator(mode="after")
    def check_config(self):
        if self.source not in {"camera", "file"}:
            raise ValueError("PC 카메라 또는 영상 파일을 선택해 주세요.")
        x1, y1, x2, y2 = self.roi
        if not (0 <= x1 < x2 <= 1 and 0 <= y1 < y2 <= 1):
            raise ValueError("감지 구역 범위를 확인해 주세요.")
        self.location = self.location.strip() or "장소 미지정"
        return self


class OccupancyRule:
    def __init__(self, config):
        self.config = config
        self.reset()

    def reset(self):
        self.since = None
        self.empty_since = None
        self.last_time = None
        self.latched = False

    def update(self, detections, observed_at):
        if self.last_time is not None and (observed_at <= self.last_time or observed_at - self.last_time > 1.5):
            self.reset()
        self.last_time = observed_at
        x1, y1, x2, y2 = self.config.roi
        count = 0
        for d in detections:
            bx1, _, bx2, by2 = d["box"]
            inside = d["class_id"] == 0 and x1 <= (bx1 + bx2) / 2 <= x2 and y1 <= by2 <= y2
            d["in_zone"] = inside
            count += int(inside)
        occupied = count >= self.config.min_people
        if occupied:
            if self.empty_since is not None and observed_at - self.empty_since > .5 and not self.latched:
                self.since = None
            self.empty_since = None
            if self.since is None:
                self.since = observed_at
        else:
            if self.empty_since is None:
                self.empty_since = observed_at
            if observed_at - self.empty_since > .5:
                self.since = None
            if observed_at - self.empty_since >= 1:
                self.latched = False
        elapsed = observed_at - self.since if self.since is not None else 0
        triggered = occupied and not self.latched and elapsed >= self.config.dwell_seconds
        if triggered:
            self.latched = True
        return {"people_in_zone": count, "elapsed": round(elapsed, 1), "triggered": triggered,
                "latched": self.latched, "state": "recorded" if self.latched else "observing" if occupied else "clear"}


def decode_frame(raw):
    if not raw or len(raw) > 1024 * 1024:
        raise HTTPException(413, "한 장면은 1MB 이하여야 합니다.")
    try:
        with Image.open(io.BytesIO(raw)) as img:
            if img.format != "JPEG" or img.width * img.height > 2_000_000 or min(img.size) < 32:
                raise ValueError("JPEG 장면 크기는 32픽셀 이상, 200만 픽셀 이하여야 합니다.")
            img.verify()
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError) as exc:
        raise HTTPException(400, "읽을 수 없는 JPEG 장면입니다.") from exc
    bgr = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)
    if bgr is None:
        raise HTTPException(400, "장면을 읽지 못했습니다.")
    return bgr


class LiveManager:
    def __init__(self):
        self.lock = threading.RLock()
        self.processing = threading.Lock()
        self.session = None

    def start(self, config):
        with self.lock:
            if self.session and time.monotonic() - self.session["last_seen"] < 5:
                raise HTTPException(409, "다른 화면에서 관제 중입니다. 해당 화면의 관제를 중지해 주세요.")
            missed = self.session["followups"] if self.session else []
            self.session = {"id": uuid.uuid4().hex, "config": config, "rule": OccupancyRule(config),
                            "tracker": IncidentTracker(config), "frames": deque(maxlen=30),
                            "seq": -1, "last_seen": time.monotonic(), "source_time": None, "snapshot": None, "pending_events": [], "followups": []}
            started = {"id": self.session["id"], "config": config.model_dump(), "detector": detector.info()}
        for item in missed:
            attach_followup(item, None)
        return started

    def get(self, session_id):
        if not self.session or self.session["id"] != session_id:
            raise HTTPException(410, "관제가 종료되었습니다. 다시 시작해 주세요.")
        return self.session

    def stop(self, session_id=None):
        missed = []
        with self.lock:
            if session_id is None or (self.session and self.session["id"] == session_id):
                missed = self.session["followups"] if self.session else []
                self.session = None
        for item in missed:
            attach_followup(item, None)
        return {"stopped": True}

    def snapshot(self, session_id):
        with self.lock:
            session = self.get(session_id)
            snapshot = session["snapshot"]
            if not snapshot or time.monotonic() - snapshot["observed_at"] > 2:
                raise HTTPException(409, "새 장면이 도착하면 다시 눌러 주세요.")
            return dict(snapshot)

    def process(self, session_id, raw, seq, source_time, save_event, event_ack=None):
        if not self.processing.acquire(blocking=False):
            raise HTTPException(429, "이전 장면을 처리 중입니다. 최신 장면으로 다시 시도해 주세요.")
        try:
            observed_at = time.monotonic()
            captured_at = datetime.now(timezone.utc).isoformat()
            with self.lock:
                session = self.get(session_id)
                if seq <= session["seq"]:
                    raise HTTPException(409, "이미 지난 장면입니다.")
                session["seq"] = seq
                config = session["config"]
                for index, event in enumerate(session["pending_events"]):
                    if event["id"] == event_ack:
                        session["pending_events"] = session["pending_events"][index + 1:]
                        break
            bgr = decode_frame(raw)
            result = detector.detect(bgr)
            pose_result = {"poses": [], "inference_ms": 0, "limited": False, "invalid": 0}
            pose_error = None
            if config.detect_falls or config.detect_presence:
                try:
                    pose_result = pose_engine.extract(bgr)
                except Exception as exc:
                    pose_error = str(exc)[:180]
            result["detections"] = merge_people(result["detections"],pose_result["poses"])
            with self.lock:
                session = self.get(session_id)
                previous = session["source_time"]
                resets = []
                missed = []
                if previous is not None and source_time <= previous:
                    missed, session["followups"] = session["followups"], []
                if previous is not None and (source_time <= previous or source_time - previous > 1.5):
                    resets.append(f"gap {source_time - previous:.2f}s")
                    session["rule"].reset()
                    session["tracker"].reset()
                    session["frames"].clear()
                if session["snapshot"] and observed_at - session["snapshot"]["observed_at"] > 1.5:
                    session["frames"].clear()
                if pose_error:
                    resets.append("pose_error")
                    session["tracker"].reset()
                session["source_time"] = source_time
                session["last_seen"] = time.monotonic()
                rule = session["rule"].update(result["detections"], observed_at)
                if rule["latched"] and not config.record_zone:
                    rule = {**rule, "state": "detected"}
                poses, incidents = session["tracker"].update(pose_result["poses"], observed_at)
                trace = {"at": captured_at, "session": session_id[:8], "seq": seq, "source_time": round(source_time, 3),
                         "people": sum(1 for d in result["detections"] if d.get("class_id") == 0),
                         "poses": len(pose_result["poses"]), "pose_invalid": pose_result.get("invalid", 0),
                         "pose_error": pose_error, "resets": resets, "dropped": session["tracker"].dropped,
                         "tracks": session["tracker"].debug, "events": [e["kind"] for e in incidents]}
                snapshot = {"raw": raw, "captured_at": captured_at, "observed_at": observed_at,
                            "source_time": source_time, "session_id": session_id,
                            "config": session["config"].model_dump(), "rule": dict(rule),
                            "detections": result["detections"], "poses": poses,
                            "inference_ms": round(result["inference_ms"] + pose_result["inference_ms"], 1)}
                session["snapshot"] = snapshot
                session["frames"].append({key: snapshot[key] for key in ("raw", "captured_at", "observed_at", "source_time")})
                due = [item for item in session["followups"] if source_time - item["detected_at"] >= FOLLOWUP_SECONDS]
                session["followups"] = [item for item in session["followups"] if item not in due]
                people = trace["people"]
                due = [(item, {"raw": raw, "captured_at": captured_at, "source_time": source_time,
                               "seconds_after": round(source_time - item["detected_at"], 1),
                               "status": followup_status(item["track_id"], poses, people)}) for item in due]
                event = None
                if rule["triggered"] and config.record_zone:
                    try:
                        event = save_event(snapshot)
                    except Exception:
                        session["rule"].latched = False
                        snapshot["rule"].update(latched=False, triggered=False, state="observing")
                        for incident in incidents:
                            session["tracker"].rollback(incident)
                        raise
                    session["pending_events"].append(event)
                    session["pending_events"] = session["pending_events"][-100:]
                for incident_index, incident in enumerate(incidents):
                    evidence = incident.get("evidence", {})
                    for name in ("upright_at", "transition_at", "horizontal_at"):
                        if name in evidence:
                            evidence[name.replace("_at", "_source_time")] = round(max(0, source_time + evidence.pop(name) - observed_at), 2)
                    incident_snapshot = {**snapshot, "incident": incident}
                    if incident["kind"] == "fall_candidate":
                        available = list(session["frames"])
                        if "upright_source_time" in evidence:
                            targets = [(evidence["upright_source_time"], "서 있음"), (evidence["transition_source_time"], "넘어짐"),
                                       (source_time, "감지 시점")]
                        else:
                            targets = [(evidence["horizontal_source_time"], "눕기 시작"), (source_time, "감지 시점")]
                        # Later labels win when two targets land on the same frame, so the detection frame keeps its name.
                        selected = {min(range(len(available)), key=lambda i: abs(available[i]["source_time"] - target)): label
                                    for target, label in targets}
                        incident_snapshot["evidence_frames"] = [{**available[i], "label": selected[i]} for i in sorted(selected)]
                    try:
                        saved = save_event(incident_snapshot)
                    except Exception:
                        for unsaved in incidents[incident_index:]:
                            session["tracker"].rollback(unsaved)
                        raise
                    session["pending_events"].append(saved)
                    session["pending_events"] = session["pending_events"][-100:]
                    if incident["kind"] == "fall_candidate":
                        session["followups"].append({"record_id": saved["id"], "track_id": incident.get("track_id"),
                                                     "detected_at": source_time, "save_event": save_event})
                pending_events = list(session["pending_events"])
            for item in missed:
                attach_followup(item, None)
            for item, frame in due:
                attach_followup(item, frame)
            write_trace(trace)
            return {**result, "seq": seq, "captured_at": captured_at, "source_time": source_time,
                    "rule": rule, "event": event, "events": pending_events, "poses": poses,
                    "pose_ms": pose_result["inference_ms"], "pose_limited": pose_result["limited"], "pose_error": pose_error,
                    "incidents": incidents}
        finally:
            self.processing.release()


live = LiveManager()
