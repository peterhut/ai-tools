"""Local checks of run.py. A stand-in replaces `claude`, so nothing calls a model.

python3 evals/refine/test_run.py
"""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

RUN = Path(__file__).with_name("run.py")
# Every turn edits the item, so a run that stops halfway leaves a partial workspace.
STAND_IN = '''#!/usr/bin/env python3
import json, os, pathlib, sys
calls = pathlib.Path(os.environ["STAND_IN_CALLS"])
turn = len(calls.read_text().splitlines()) if calls.exists() else 0
with calls.open("a") as f: f.write("call\\n")
item = pathlib.Path("tracker/210.md")
item.write_text(item.read_text() + f"turn {turn}\\n")
mode = os.environ["STAND_IN_MODE"] if turn == 1 else "ok"
if mode != "silent":
    print(json.dumps({"type": "result", "subtype": "success", "is_error": mode == "reported", "session_id": "s"}))
sys.exit(mode == "failed")
'''


class SourceTrial(unittest.TestCase):
    def attempt(self, mode, spoil=None):
        """Run a refine trial, then a recipient of it. Return the recipient's process and what it started."""
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            calls, stand_in = folder / "calls", folder / "bin/claude"
            stand_in.parent.mkdir()
            stand_in.write_text(STAND_IN)
            stand_in.chmod(0o755)
            env = os.environ | {"PATH": f"{stand_in.parent}:{os.environ['PATH']}", "STAND_IN_CALLS": str(calls),
                                "STAND_IN_MODE": mode}

            def run(case):
                return subprocess.run([sys.executable, RUN, folder / "out", case], env=env, capture_output=True, text=True)

            source = json.loads(run("candidate/review").stdout)["trial"]
            record = folder / "out/r" / source
            self.assertIn("turn 1", (record / "workspace/tracker/210.md").read_text())
            if spoil:
                (record / spoil).unlink()
            before = len(calls.read_text().splitlines())
            done = run(f"recipient/{source}/contrary")
            started = len(calls.read_text().splitlines()) - before
            return done, started, len(list((folder / "out/r").iterdir())) - 1

    def test_completed_source_is_used(self):
        done, started, records = self.attempt("ok")
        self.assertEqual((done.returncode, started, records), (0, 2, 1), done.stderr)

    def test_incomplete_source_is_rejected_before_staging(self):
        for mode, spoil in (("failed", None), ("reported", None), ("silent", None), ("ok", "turn1.jsonl"),
                            ("ok", "diff.patch")):
            with self.subTest(mode=mode, missing=spoil):
                done, started, records = self.attempt(mode, spoil)
                self.assertNotEqual(done.returncode, 0)
                self.assertIn("did not complete", done.stderr)
                self.assertEqual((started, records), (0, 0))


if __name__ == "__main__":
    unittest.main()
