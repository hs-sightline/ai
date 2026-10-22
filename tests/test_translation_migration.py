import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from contextlib import closing

from scripts.translate_saved_records import translate_records


class MigrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.db = Path(self.temp.name) / "records.db"
        self.original = json.dumps({"text": "A person stands.", "messages": []})
        with closing(sqlite3.connect(self.db)) as conn, conn:
            conn.execute("CREATE TABLE analyses (id TEXT PRIMARY KEY, payload TEXT, status TEXT, note TEXT, created_at TEXT, updated_at TEXT)")
            conn.execute("INSERT INTO analyses VALUES (?,?,?,?,?,?)", (
                "record", self.original, "resolved", "관리자 메모", "first", "reviewed"))

    @staticmethod
    def translate(payload):
        return {**payload, "text": "사람이 서 있습니다.", "text_original": payload["text"]}

    def test_migration_keeps_review_metadata_and_complete_backup(self):
        report = translate_records(self.db, self.translate)
        with closing(sqlite3.connect(self.db)) as conn, conn:
            row = conn.execute("SELECT payload,status,note,created_at,updated_at FROM analyses").fetchone()
        self.assertEqual(json.loads(row[0])["text_original"], "A person stands.")
        self.assertEqual(row[1:], ("resolved", "관리자 메모", "first", "reviewed"))
        with closing(sqlite3.connect(report["backup"])) as conn, conn:
            self.assertEqual(conn.execute("SELECT payload FROM analyses").fetchone()[0], self.original)
        self.assertEqual(report["translated"], ["record"])

    def test_concurrent_new_description_is_not_overwritten(self):
        newer = json.dumps({"text": "A newer description.", "messages": [{"answer": "New answer"}]})

        def racing_translation(payload):
            with closing(sqlite3.connect(self.db)) as conn, conn:
                conn.execute("UPDATE analyses SET payload=?", (newer,))
            return self.translate(payload)

        report = translate_records(self.db, racing_translation)
        with closing(sqlite3.connect(self.db)) as conn, conn:
            self.assertEqual(conn.execute("SELECT payload FROM analyses").fetchone()[0], newer)
        self.assertEqual(report["skipped"], ["record"])
        self.assertFalse(report["translated"])
