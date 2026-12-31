import subprocess
import unittest

from run import ROOT
from stage1 import BASE, HERE, SKILL
from variants import candidate, ENTRIES, MATRIX


class StageTwoVariants(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.released = subprocess.check_output(
            ["git", "-C", ROOT, "show", f"{BASE}:plugins/{SKILL}"], text=True
        )
        cls.paragraph = (HERE / "focused.txt").read_text() + "\n"

    def test_baselines(self):
        self.assertEqual(candidate("released", self.released), self.released)
        focused = candidate("focused", self.released)
        self.assertEqual(focused.count(self.paragraph), 1)
        self.assertEqual(focused.replace(self.paragraph, ""), self.released)

    def test_map_guidance_differs_only_in_presentation(self):
        entries = candidate("entries", self.released)
        self.assertEqual(entries.count(self.paragraph), 1)
        self.assertEqual(entries.replace(self.paragraph, ""), (HERE / "commitment.md").read_text())
        matrix = candidate("matrix", self.released)
        self.assertEqual(matrix.count(MATRIX), 1)
        self.assertEqual(matrix.replace(MATRIX, ENTRIES), entries)

    def test_unknown_variant_fails(self):
        with self.assertRaises(ValueError):
            candidate("entry", self.released)
