"""Translate existing generated text, with a consistent backup and guarded updates."""
import argparse
import json
import sqlite3
import sys
from contextlib import closing
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app.translation import localize_payload


def translate_records(db_path, translate=localize_payload):
    db_path = Path(db_path)
    backup = db_path.with_name(db_path.stem + "-before-korean-" + datetime.now().strftime("%Y%m%d-%H%M%S-%f") + ".db")
    with closing(sqlite3.connect(db_path, timeout=15)) as source, closing(sqlite3.connect(backup)) as dest:
        source.backup(dest)
        rows = source.execute("SELECT id, payload FROM analyses ORDER BY created_at DESC").fetchall()
    changed, skipped = [], []
    for record_id, original in rows:
        payload = json.loads(original)
        localized = translate(payload)
        if localized == payload:
            continue
        # A running analysis might update this record while it is translated.
        # Compare the payload so newer questions/descriptions can never be overwritten.
        with closing(sqlite3.connect(db_path, timeout=15)) as conn, conn:
            count = conn.execute("UPDATE analyses SET payload=? WHERE id=? AND payload=?",
                                 (json.dumps(localized, ensure_ascii=False), record_id, original)).rowcount
        (changed if count else skipped).append(record_id)
        print(f"{'Translated' if count else 'Concurrent update, skipped'}: {record_id}", flush=True)
    return {"backup": str(backup), "total": len(rows), "translated": changed, "skipped": skipped}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--db", type=Path, default=ROOT / "data" / "sightline.db")
    args = parser.parse_args()
    report = translate_records(args.db)
    print(json.dumps(report, ensure_ascii=False, indent=2), flush=True)
    (ROOT / "data" / "korean-migration-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if report["skipped"]:
        raise SystemExit(2)
