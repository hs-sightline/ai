import copy
import io
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from fastapi.testclient import TestClient
from PIL import Image

import app.main as server
from app.live import LiveConfig
from app.translation import KoreanTranslator, MODEL_ID, localize_payload


def translated(text, korean="사람이 바닥에 앉아 있습니다."):
    return {"text": korean, "text_original": text,
            "translation": {"model": MODEL_ID, "source_language": "en",
                            "target_language": "ko", "seconds": 0.2, "local": True}}


class PayloadTranslationTests(unittest.TestCase):
    def test_only_generated_answers_change_and_input_is_not_mutated(self):
        payload = {
            "text": "구역 안에서 사람이 15초 이상 관찰되었습니다. MediaPipe Pose",
            "question": "Describe the scene.", "source": "original.jpg",
            "description": {"text": "A person is sitting on the floor.", "model": "vision"},
            "messages": [{"question": "What is visible?", "model_question": "Describe visible actions.",
                          "answer": "A person is standing."}],
            "live": {"incident": {"text": "장기 체류 후보", "source": "camera"}},
            "note": "Reviewer entered this in English.",
        }
        original = copy.deepcopy(payload)
        translator = Mock()
        translator.translate.side_effect = translated
        result = localize_payload(payload, translator)
        self.assertEqual(payload, original)
        self.assertEqual(result["text"], original["text"])
        self.assertNotIn("text_original", result)
        for key in ("question", "source", "live", "note"):
            self.assertEqual(result[key], original[key])
        self.assertEqual(result["description"]["text_original"], original["description"]["text"])
        self.assertEqual(result["description"]["model"], "vision")
        message = result["messages"][0]
        self.assertEqual(message["answer_original"], original["messages"][0]["answer"])
        for key in ("question", "model_question"):
            self.assertEqual(message[key], original["messages"][0][key])
        self.assertEqual(translator.translate.call_count, 2)

    def test_legacy_root_description_and_answers_are_idempotent(self):
        translator = Mock()
        translator.translate.side_effect = translated
        payload = {"text": "A person is visible.",
                   "description": {"text": "The person is sitting."},
                   "messages": [{"question": "상황은?", "answer": "The person is standing."}]}
        first = localize_payload(payload, translator)
        second = localize_payload(first, translator)
        self.assertEqual(first, second)
        self.assertEqual(translator.translate.call_count, 3)
        self.assertEqual(first["text_original"], payload["text"])
        self.assertEqual(first["translation"]["target_language"], "ko")
        self.assertEqual(first["description"]["text_original"], payload["description"]["text"])

    def test_existing_originals_are_never_overwritten(self):
        payload = {"text": "Retained result", "text_original": "Original source",
                   "description": {"text": "Retained description", "text_original": "First description"},
                   "messages": [{"answer": "Retained answer", "answer_original": "First answer"}]}
        translator = Mock()
        self.assertEqual(localize_payload(payload, translator), payload)
        translator.translate.assert_not_called()


class TranslatorCacheTests(unittest.TestCase):
    def test_korean_and_empty_text_do_not_load_a_model(self):
        translator = KoreanTranslator()
        with patch.object(translator, "load") as load, patch.object(translator, "_translate") as infer:
            for value in ("", "사람이 관찰되었습니다.", "MediaPipe Pose가 감지했습니다."):
                self.assertEqual(translator.translate(value), {"text": value})
        load.assert_not_called()
        infer.assert_not_called()

    def test_cache_reuses_normalized_input_but_keeps_exact_original(self):
        translator = KoreanTranslator()
        with patch.object(translator, "load"), patch.object(translator, "_translate", return_value="사람이 서 있습니다.") as infer:
            first = translator.translate("A person is standing.")
            second = translator.translate("  A person is standing.  ")
        infer.assert_called_once_with("A person is standing.")
        self.assertEqual(first["text"], second["text"])
        self.assertEqual(second["text_original"], "  A person is standing.  ")
        self.assertEqual(second["translation"]["seconds"], 0.0)

    def test_cache_is_bounded_and_recently_used_entry_survives(self):
        translator = KoreanTranslator()
        with patch.object(translator, "load"), patch.object(translator, "_translate", return_value="번역 결과입니다.") as infer:
            for index in range(256):
                translator.translate(f"Scene {index}")
            translator.translate("Scene 0")
            translator.translate("Scene 256")
            self.assertEqual(len(translator.cache), 256)
            self.assertIn("Scene 0", translator.cache)
            self.assertNotIn("Scene 1", translator.cache)
            translator.translate("Scene 1")
        self.assertEqual(infer.call_count, 258)

    def test_failed_translation_is_retried_and_not_cached(self):
        translator = KoreanTranslator()
        with patch.object(translator, "load"), patch.object(translator, "_translate", side_effect=[RuntimeError("temporary failure"), "사람이 서 있습니다."]) as infer:
            with self.assertRaisesRegex(RuntimeError, "temporary failure"):
                translator.translate("A person is standing.")
            self.assertEqual(len(translator.cache), 0)
            self.assertEqual(translator.translate("A person is standing.")["text"], "사람이 서 있습니다.")
        self.assertEqual(infer.call_count, 2)


class TranslationPersistenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.patches = [patch.object(server, "DATA", root),
                        patch.object(server, "MEDIA", root / "media"),
                        patch.object(server, "DB", root / "test.db"),
                        patch.object(server, "jobs", {})]
        for item in self.patches:
            item.start()
        self.context = TestClient(server.app)
        self.client = self.context.__enter__()

    def tearDown(self):
        self.context.__exit__(None, None, None)
        for item in reversed(self.patches):
            item.stop()
        self.temp.cleanup()

    def await_job(self, response):
        self.assertEqual(response.status_code, 200, response.text)
        job_id = response.json()["job_id"]
        for _ in range(100):
            job = self.client.get("/api/jobs/" + job_id).json()
            if job["status"] in {"completed", "failed"}:
                self.assertEqual(job["status"], "completed", job)
                return job["result"]
            time.sleep(0.02)
        self.fail("Translation fixture job did not finish")

    def test_live_description_and_question_preserve_sources_in_database(self):
        buffer = io.BytesIO()
        Image.new("RGB", (160, 100), "gray").save(buffer, format="JPEG")
        snapshot = {"raw": buffer.getvalue(), "session_id": "translation-test",
                    "captured_at": server.now(), "source_time": 1,
                    "config": LiveConfig(source="file").model_dump(),
                    "rule": {"people_in_zone": 1}, "detections": [], "inference_ms": 10}
        item = server.save_live_snapshot(snapshot)
        record_id = item["id"]
        rule_text = item["analysis"]["text"]
        fixture = {**translated("A person is sitting on the floor."),
                   "model": "vision-fixture", "seconds": 1.1, "vision_seconds": 0.9}
        with patch.object(server.vision, "infer", return_value=fixture):
            self.await_job(self.client.post("/api/live/sessions/translation-test/describe",
                                          json={"event_id": record_id}))
            self.await_job(self.client.post(f"/api/analyses/{record_id}/questions",
                                          json={"question": "무슨 상황이야?", "preset": "summary"}))
        saved = self.client.get(f"/api/analyses/{record_id}").json()["analysis"]
        self.assertEqual(saved["text"], rule_text)
        self.assertEqual(saved["description"]["text"], fixture["text"])
        self.assertEqual(saved["description"]["text_original"], fixture["text_original"])
        self.assertEqual(saved["description"]["translation"], fixture["translation"])
        answer = saved["messages"][0]
        self.assertEqual(answer["question"], "무슨 상황이야?")
        self.assertEqual(answer["answer"], fixture["text"])
        self.assertEqual(answer["answer_original"], fixture["text_original"])
        self.assertEqual(answer["translation"], fixture["translation"])
        standalone = server.save_live_snapshot(snapshot, fixture)["analysis"]
        for key in ("text", "text_original", "translation", "vision_seconds"):
            self.assertEqual(standalone[key], fixture[key])


if __name__ == "__main__":
    unittest.main()
