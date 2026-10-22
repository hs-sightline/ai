"""English-to-Korean model inference on this PC; preserves every source answer."""
import copy
import os
import re
import threading
import time
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL_ID = "Helsinki-NLP/opus-mt-tc-big-en-ko"
MODEL_DIR = ROOT / "models" / "opus-en-ko"


def needs_translation(text):
    return bool(text and re.search(r"[A-Za-z]", text) and not re.search(r"[가-힣]", text))


class KoreanTranslator:
    def __init__(self):
        self.tokenizer = None
        self.model = None
        self.lock = threading.RLock()
        self.cache = OrderedDict()
        self.status = "not_loaded"
        self.error = None

    def info(self):
        return {"id": MODEL_ID, "status": self.status, "error": self.error,
                "installed": (MODEL_DIR / "download-complete.json").is_file(),
                "source_language": "en", "target_language": "ko",
                "device": "CPU", "local": True, "license": "CC-BY-4.0"}

    def load(self):
        with self.lock:
            if self.model is not None:
                return self.info()
            if not self.info()["installed"]:
                raise RuntimeError("한국어 번역 모델이 없습니다. setup.ps1을 실행해 준비해 주세요.")
            self.status, self.error = "loading", None
            try:
                import torch
                from transformers import MarianMTModel, MarianTokenizer
                torch.set_num_threads(min(4, os.cpu_count() or 4))
                tokenizer = MarianTokenizer(
                    source_spm=str(MODEL_DIR / "source.spm"),
                    target_spm=str(MODEL_DIR / "target.spm"),
                    vocab=str(MODEL_DIR / "source-reconstructed.json"),
                    target_vocab_file=str(MODEL_DIR / "target-reconstructed.json"),
                    separate_vocabs=True, source_lang="en", target_lang="ko", model_max_length=512,
                )
                model = MarianMTModel.from_pretrained(
                    str(MODEL_DIR), dtype=torch.float32, use_safetensors=True,
                    local_files_only=True,
                ).cpu().eval()
                self.tokenizer, self.model = tokenizer, model
                self.status = "ready"
            except Exception as exc:
                self.status, self.error = "error", str(exc)[:500]
                raise RuntimeError("한국어 번역 모델을 준비하지 못했습니다. 모델 설치를 확인해 주세요.") from exc
            return self.info()

    def _translate(self, text):
        import torch
        # Keep short descriptions together for context; chunk longer text without truncation.
        sentences = [text] if len(self.tokenizer.encode(text)) <= 440 else [
            s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]
        chunks = []
        for sentence in sentences:
            ids = self.tokenizer.encode(sentence, add_special_tokens=False)
            if len(ids) <= 440:
                chunks.append(sentence)
            else:
                chunks.extend(self.tokenizer.decode(ids[i:i + 440], skip_special_tokens=True)
                              for i in range(0, len(ids), 440))
        outputs = []
        for start in range(0, len(chunks), 4):
            batch = self.tokenizer(chunks[start:start + 4], return_tensors="pt", padding=True,
                                   truncation=False)
            with torch.inference_mode():
                generated = self.model.generate(**batch, max_new_tokens=512, num_beams=4,
                                                do_sample=False, renormalize_logits=True)
            for tokens in generated:
                if len(tokens) >= 513 or int(tokens[-1]) not in {self.tokenizer.eos_token_id, self.tokenizer.pad_token_id}:
                    raise RuntimeError("한국어 번역이 중간에 끝났습니다. 다시 분석해 주세요.")
            outputs.extend(self.tokenizer.batch_decode(generated, skip_special_tokens=True))
        result = " ".join(s.strip() for s in outputs).strip()
        if not re.search(r"[가-힣]", result):
            raise RuntimeError("한국어 번역을 생성하지 못했습니다. 다시 분석해 주세요.")
        return result

    def translate(self, text):
        if not needs_translation(text):
            return {"text": text}
        source = text.strip()
        with self.lock:
            if source in self.cache:
                translated = self.cache.pop(source)
                self.cache[source] = translated
                elapsed = 0.0
            else:
                self.load()
                started = time.monotonic()
                translated = self._translate(source)
                elapsed = round(time.monotonic() - started, 2)
                self.cache[source] = translated
                if len(self.cache) > 256:
                    self.cache.popitem(last=False)
        return {"text": translated, "text_original": text,
                "translation": {"model": MODEL_ID, "source_language": "en",
                                "target_language": "ko", "seconds": elapsed, "local": True}}


korean = KoreanTranslator()


def localize_payload(payload, translator=None):
    """Translate only generated answers, preserving rules, questions and review metadata."""
    translator = translator or korean
    result = copy.deepcopy(payload)
    for target in [result, result.get("description")]:
        if isinstance(target, dict) and not target.get("text_original") and needs_translation(target.get("text")):
            target.update(translator.translate(target["text"]))
    for message in result.get("messages", []):
        if not message.get("answer_original") and needs_translation(message.get("answer")):
            translated = translator.translate(message["answer"])
            message.update(answer=translated["text"], answer_original=translated["text_original"],
                           translation=translated["translation"])
    return result
