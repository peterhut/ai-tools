import contextlib
from pathlib import Path
import tempfile
import unittest

from stage2 import permit


class Schedule(unittest.TestCase):
    def setUp(self):
        self.enterContext(contextlib.chdir(self.enterContext(tempfile.TemporaryDirectory())))
        self.rows = []

    def attempt(self, group, case, variant, mode="1", *, expected=True):
        row = dict(group=group, case=case, variant=variant, mode=mode, status="started")
        self.assertEqual(permit(self.rows, row), expected, row)
        if expected:
            self.rows.append(row)
            self.assertFalse(permit(self.rows, row))
            row["status"] = "complete"

    def test_discovery(self):
        for case in ("map", "use", "review", "investigate", "refine"):
            self.attempt("discovery", case, "released", "names")
            self.attempt("discovery", case, "entries", "names", expected=False)
            Path("inspected-" + case).touch()
            self.attempt("discovery", case, "entries", "names")
            self.attempt("discovery", case, "entries", "descriptions")
            self.attempt("discovery", case, "released", "descriptions", expected=case in ("map", "use"))
        self.attempt("discovery", "use", "entries", "control-names")
        self.attempt("discovery", "map", "entries", "control-descriptions", expected=False)
        self.assertEqual(len(self.rows), 18)

    def test_transfer(self):
        for case in ("a", "b"):
            self.attempt("transfer", case, "released")
            Path("inspected-" + case).touch()
            for variant in ("focused", "entries"):
                self.attempt("transfer", case, variant)
        self.attempt("transfer", "a", "released", "2", expected=False)
        Path("continue-transfer").touch()
        for case in ("a", "b"):
            self.attempt("transfer", case, "judge", expected=False)
            for variant in ("released", "focused", "entries"):
                self.attempt("transfer", case, variant, "2")
            self.attempt("transfer", case, "judge")
        self.assertEqual(len(self.rows), 14)

    def test_breadth(self):
        for mode in ("1", "2"):
            for variant in ("focused", "matrix", "entries"):
                self.attempt("breadth", "breadth", variant, mode)
                Path("inspected-breadth").touch()
        for mode in ("1", "2"):
            self.attempt("breadth", "breadth", "judge", mode)
        self.assertEqual(len(self.rows), 8)
