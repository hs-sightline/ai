"""Install the pinned official OPUS English-to-Korean translation checkpoint."""
import hashlib
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "models" / "opus-en-ko"
REPO = "Helsinki-NLP/opus-mt-tc-big-en-ko"
REVISION = "ae8606b7b29a495f31ce679cee2007f536a3a5ce"
FILES = {
    "README.md": 7656, "config.json": 1068, "generation_config.json": 293,
    "model.safetensors": 418346322, "source.spm": 789870,
    "target.spm": 815483, "special_tokens_map.json": 65,
    "tokenizer_config.json": 341, "vocab.json": 958876,
}
HASHES = {
    "model.safetensors": "f7d6ccf642f1672e6b06d46bc406a3f12220b70603f6745dfbce5c097f8511c2",
    "source.spm": "3d0591e65c49541d82f48df33d7b322c3d4ee7aa0ee8747f9a7f9355dbf22c95",
    "target.spm": "3d2aa641a0890d8966ab8703b109895a4e522713ce99b4a0192bfacb495bc97c",
}


def checksum(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def download():
    FOLDER.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for name, size in FILES.items():
        path = FOLDER / name
        valid = path.is_file() and path.stat().st_size == size
        if valid and name in HASHES:
            valid = checksum(path) == HASHES[name]
        if not valid:
            partial = FOLDER / (name + ".partial")
            url = f"https://huggingface.co/{REPO}/resolve/{REVISION}/{name}"
            with urllib.request.urlopen(url, timeout=90) as source, partial.open("wb") as out:
                total = 0
                while chunk := source.read(1024 * 1024):
                    out.write(chunk)
                    total += len(chunk)
                    if total % (64 * 1024 * 1024) == 0:
                        print(f"{name}: {total // 1024 // 1024} MB", flush=True)
            if partial.stat().st_size != size:
                raise RuntimeError(f"{name}: incomplete download")
            if name in HASHES and checksum(partial) != HASHES[name]:
                raise RuntimeError(f"{name}: checksum mismatch")
            partial.replace(path)
        manifest[name] = {"size": size, "sha256": checksum(path)}
        print(f"{name}: verified", flush=True)
    # The upstream vocab.json is the target vocabulary, even for source encoding.
    # Rebuild BOTH ID maps from the pinned SentencePiece models and keep originals.
    import sentencepiece as spm
    for language in ("source", "target"):
        processor = spm.SentencePieceProcessor(model_file=str(FOLDER / (language + ".spm")))
        vocab = {processor.id_to_piece(i): i for i in range(processor.get_piece_size())}
        vocab["<pad>"] = 32000
        path = FOLDER / (language + "-reconstructed.json")
        # Marian opens JSON using the system encoding (cp949 on Korean Windows).
        # ASCII escapes retain all Unicode tokens and are readable in both modes.
        path.write_text(json.dumps(vocab, ensure_ascii=True), encoding="utf-8")
        manifest[path.name] = {"size": path.stat().st_size, "sha256": checksum(path)}
    (FOLDER / "download-complete.json").write_text(json.dumps({
        "model": REPO, "revision": REVISION, "license": "CC-BY-4.0", "files": manifest,
        "modification": "Separate source/target ID maps reconstructed from the original SentencePiece files; weights unchanged.",
    }, indent=2), encoding="utf-8")


if __name__ == "__main__":
    download()
