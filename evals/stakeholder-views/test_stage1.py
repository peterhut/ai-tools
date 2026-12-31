import contextlib
import json
from pathlib import Path
import tempfile
import unittest

import stage1


class StageOne(unittest.TestCase):
    def setUp(self):
        folder = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(contextlib.chdir(folder))
        self.rows = []

    def record(self, cell):
        self.assertIn(cell, stage1.allowed(self.rows))
        variant, version = cell
        self.rows.append(dict(variant=variant, version=version, status="complete", id=str(len(self.rows)+1)))

    def test_pilots_stop_and_budget(self):
        for version in stage1.VERSIONS:
            self.record(("released", version))
            self.assertFalse(stage1.allowed(self.rows))
            Path("inspected-" + version).touch()
        for cell in stage1.allowed(self.rows):
            self.record(cell)
        self.assertEqual(len(self.rows), 6)
        self.assertFalse(stage1.allowed(self.rows))
        Path("detection").touch()
        for _ in range(2):
            for cell in stage1.CELLS:
                self.record(cell)
                self.assertNotIn(cell, stage1.allowed(self.rows) if len(self.rows) % 6 else set())
        for version in stage1.VERSIONS:
            self.record(("judge", version))
        self.assertEqual(len(self.rows), 20)
        self.assertFalse(stage1.allowed(self.rows))

    def test_interrupted_run_stops(self):
        self.record(("released", "a"))
        Path("inspected-a").touch()
        self.rows[0]["status"] = "started"
        self.assertFalse(stage1.allowed(self.rows))

    def test_only_regular_nonempty_deliveries(self):
        path = Path("assessment.md")
        with self.assertRaises(FileNotFoundError):
            stage1.delivery(path)
        path.touch()
        with self.assertRaises(ValueError):
            stage1.delivery(path)
        path.write_text("answer")
        link = Path("link")
        link.symlink_to(path)
        with self.assertRaises(ValueError):
            stage1.delivery(link)
        self.assertEqual(stage1.delivery(path), "answer")

    def test_panel(self):
        trial = Path("judge")
        work = trial / "session/work"
        work.mkdir(parents=True)
        for i in range(18):
            item = str(i+1)
            self.rows.append(dict(variant=stage1.VARIANTS[i % 3], version="ab"[i % 2], id=item))
            prior = Path("trials", item)
            (prior / "session/tmp").mkdir(parents=True)
            (prior / "reply.md").write_text("reply")
            (prior / "assessment.md").write_text("map")
            (prior / "session/tmp/scratch.md").write_text("private")
            (prior / "trace.jsonl").write_text("private")
        stage1.package(self.rows, "a", trial, work)
        self.assertEqual(set(json.loads((trial / "key.json").read_text())), set(map(str, range(1,19,2))))
        self.assertEqual(len(list(work.iterdir())), 9)
        self.assertEqual(len(list(work.rglob("*.md"))), 18)
        self.assertFalse(list(work.rglob("*.json*")))
