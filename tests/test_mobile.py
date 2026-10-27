import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import cv2
import numpy as np
from fastapi import HTTPException
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app.live import LiveConfig, LiveManager
from app.mobile import CameraInput, MobileBridge, sample_path, validate_rtsp
import app.main as server

TRACE_TEMP = tempfile.TemporaryDirectory()
TRACE_PATCH = patch("app.live.TRACE_DIR", Path(TRACE_TEMP.name))


def setUpModule():
    # Keep test frames out of the real field-test trace in data/logs.
    TRACE_PATCH.start()


def tearDownModule():
    TRACE_PATCH.stop()
    TRACE_TEMP.cleanup()


class FakeCapture:
    def __init__(self):
        self.index = 0
        self.released = False

    def get(self, prop):
        return 10 if prop == cv2.CAP_PROP_FPS else 20

    def set(self, prop, value):
        self.index = value
        return True

    def read(self):
        return True, np.full((64, 96, 3), min(255, int(self.index * 10)), dtype=np.uint8)

    def release(self):
        self.released = True


class MobileTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "samples").mkdir()
        (self.root / "samples" / "staged-fall.mp4").touch()
        self.manager = LiveManager()
        self.cap = FakeCapture()
        self.bridge = MobileBridge(lambda snapshot: {"id": "a" * 32}, self.root, self.manager,
                                   lambda camera, root: self.cap, warmup=False)

    def tearDown(self):
        self.bridge.stop()
        self.temp.cleanup()

    def wait_until(self, predicate, timeout=3):
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if predicate():
                return
            time.sleep(.02)
        self.fail("Camera worker did not reach the expected state")

    def test_rtsp_validation_and_persistent_registration(self):
        for value in ["file:///etc/passwd", "C:\\video.mp4", "http://127.0.0.1/", "rtsp://", "rtsp://host:99999/a", "rtsp://host/a\nb"]:
            with self.assertRaises(ValueError):
                validate_rtsp(value)
        self.assertEqual(validate_rtsp("rtsp://camera.local:554/live"), "rtsp://camera.local:554/live")
        with self.assertRaises(ValidationError):
            CameraInput(name="x", location="x", kind="sample", source="rtsp://camera/live")
        registered = self.bridge.register(CameraInput(name="  복도  ", location="중앙관", source="rtsp://camera/live"))
        reopened = MobileBridge(lambda _: None, self.root)
        self.assertEqual(reopened.cameras()["items"][-1]["name"], "복도")
        self.assertEqual(len(reopened.cameras()["items"]), 3)
        self.bridge.delete(registered["id"])
        self.assertEqual(len(self.bridge.cameras()["items"]), 2)

    def test_sample_ids_cannot_select_arbitrary_files(self):
        with self.assertRaises(HTTPException):
            sample_path({"id": "../../outside", "kind": "sample", "source": "C:/secret"}, self.root)
        resolved = sample_path({"id": "demo-fall", "kind": "sample", "source": "C:/secret"}, self.root)
        self.assertEqual(resolved, (self.root / "samples" / "staged-fall.mp4").resolve())
        with self.assertRaises(HTTPException):
            self.bridge.delete("demo-fall")

    def test_stop_does_not_terminate_existing_browser_session(self):
        browser = self.manager.start(LiveConfig())
        self.bridge.stop()
        self.assertEqual(self.manager.session["id"], browser["id"])
        with self.assertRaises(HTTPException) as raised:
            self.bridge.start("demo-fall", LiveConfig())
        self.assertEqual(raised.exception.status_code, 409)
        self.assertEqual(self.manager.session["id"], browser["id"])

    def test_pause_keeps_preview_and_resume_resets_tracking_then_eof_cleans_session(self):
        fixture = {"detections": [], "inference_ms": 1, "width": 96, "height": 64}
        with patch("app.live.detector.detect", return_value=fixture):
            self.bridge.start("demo-fall", LiveConfig(detect_falls=False, detect_presence=False))
            self.wait_until(lambda: self.bridge.snapshot()["result"] is not None)
            self.bridge.pause()
            first_seq = self.bridge.snapshot()["frame_seq"]
            self.wait_until(lambda: self.bridge.snapshot()["frame_seq"] > first_seq)
            self.assertTrue(self.bridge.snapshot()["paused"])
            self.assertIsNone(self.bridge.snapshot()["result"])
            self.assertIsNone(self.manager.session["snapshot"])
            self.assertIsNotNone(self.bridge.jpeg)
            self.bridge.pause(False)
            self.wait_until(lambda: self.bridge.snapshot()["ended"])
            self.assertIsNone(self.manager.session)
            self.assertTrue(self.cap.released)
            self.assertFalse(self.bridge.snapshot()["running"])
            self.assertIsNone(self.bridge.snapshot()["error"])

    def test_connection_failure_cleans_owned_session(self):
        def fail(camera, root):
            raise HTTPException(503, "연결 실패")
        self.bridge.capture_factory = fail
        self.bridge.start("demo-fall", LiveConfig())
        self.wait_until(lambda: not self.bridge.snapshot()["running"])
        self.assertEqual(self.bridge.snapshot()["error"], "연결 실패")
        self.assertIsNone(self.manager.session)

    def test_emulator_host_allowed_but_foreign_host_and_origin_rejected(self):
        client = TestClient(server.app, base_url="http://10.0.2.2:8765")
        self.assertEqual(client.get("/api/mobile/state").status_code, 200)
        self.assertEqual(client.get("/api/mobile/state", headers={"Host": "untrusted.example"}).status_code, 400)
        self.assertEqual(client.post("/api/mobile/stop", headers={"Origin": "https://untrusted.example"}).status_code, 403)


if __name__ == "__main__":
    unittest.main()
