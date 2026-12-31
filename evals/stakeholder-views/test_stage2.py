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

    def test_stale_inspection_cannot_advance_an_unfinished_pilot(self):
        for case in ("map", "a", "breadth"):
            Path("inspected-" + case).touch()
        self.attempt("discovery", "map", "entries", "names", expected=False)
        self.attempt("transfer", "a", "released")
        for status in ("started", "failed"):
            self.rows[0]["status"] = status
            self.attempt("transfer", "b", "released", expected=False)
            self.attempt("transfer", "a", "focused", expected=False)
        self.attempt("breadth", "breadth", "matrix", expected=False)

    def test_terra_attempts_cost_budget_without_joining_the_comparison(self):
        self.rows = [dict(group="transfer", case="a", variant="released", mode="1",
                          model="gpt-6.1-terra", status=status) for status in ("failed", "complete")]
        Path("inspected-a").touch()
        self.attempt("transfer", "a", "focused", expected=False)
        self.attempt("transfer", "a", "released")
        self.attempt("transfer", "a", "focused")
        self.rows += [dict(self.rows[0]) for _ in range(10)]
        self.attempt("transfer", "b", "released", expected=False)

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
