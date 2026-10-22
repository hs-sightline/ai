"""Real local inference; no API, synthetic answers, or remote custom code."""
import os
import threading
import time
from pathlib import Path
from .translation import korean

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("HF_HOME", str(ROOT / "models"))
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
MODEL_ID = "HuggingFaceTB/SmolVLM2-500M-Video-Instruct"


class VisionModel:
    def __init__(self):
        self.processor = None
        self.model = None
        self.lock = threading.RLock()
        self.status = "not_loaded"
        self.error = None
        self.load_seconds = None

    def info(self):
        local = ROOT / "models" / "smolvlm2-500m"
        downloading = (local / "model.safetensors.partial").exists() and not (local / "download-complete.json").exists()
        status = "downloading" if downloading and self.model is None else self.status
        return {"id": MODEL_ID, "status": status, "error": self.error,
                "device": "CPU", "language": "English", "display_language": "Korean", "license": "Apache-2.0",
                "load_seconds": self.load_seconds, "local": True}

    def load(self):
        with self.lock:
            if self.model is not None:
                return self.info()
            if self.info()["status"] == "downloading":
                raise RuntimeError("최초 모델 다운로드가 진행 중입니다. 완료 후 다시 분석해 주세요.")
            self.status, self.error = "loading", None
            start = time.monotonic()
            try:
                import torch
                from transformers import AutoProcessor, AutoModelForImageTextToText
                torch.set_num_threads(min(6, os.cpu_count() or 4))
                local = ROOT / "models" / "smolvlm2-500m"
                source = str(local) if (local / "download-complete.json").exists() else MODEL_ID
                processor = AutoProcessor.from_pretrained(source)
                processor.image_processor.size = {"longest_edge": 512}
                processor.image_processor.do_image_splitting = False
                model = AutoModelForImageTextToText.from_pretrained(
                    source, torch_dtype=torch.float32, attn_implementation="sdpa",
                    use_safetensors=True,
                ).to("cpu").eval()
                self.processor, self.model = processor, model
                self.status = "ready"
                self.load_seconds = round(time.monotonic() - start, 1)
            except Exception as exc:
                self.status = "error"
                self.error = str(exc)[:600]
                raise
            return self.info()

    def infer(self, frames, question, max_new_tokens=140):
        with self.lock:
            self.load()
            import torch
            start = time.monotonic()
            messages = [{"role": "user", "content": [
                *[{"type": "image"} for _ in frames],
                {"type": "text", "text": question},
            ]}]
            prompt = self.processor.apply_chat_template(
                messages, tokenize=False, add_generation_prompt=True)
            inputs = self.processor(text=prompt, images=[[f.convert("RGB") for f in frames]],
                                    return_tensors="pt")
            with torch.inference_mode():
                generated = self.model.generate(**inputs, max_new_tokens=max_new_tokens,
                                                do_sample=False, use_cache=True)
            result = self.processor.batch_decode(
                generated[:, inputs["input_ids"].shape[1]:], skip_special_tokens=True)[0].strip()
            if not result:
                raise RuntimeError("모델이 답변을 생성하지 못했습니다. 다른 장면으로 다시 시도해 주세요.")
            vision_seconds = round(time.monotonic() - start, 1)
            translated = korean.translate(result)
            return {**translated, "seconds": round(time.monotonic() - start, 1),
                    "vision_seconds": vision_seconds, "model": MODEL_ID}


vision = VisionModel()
