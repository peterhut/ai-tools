import contextlib
import io
import json
import tempfile
import unittest

from stockroom import cli

COUNTS = [{"item": "tea", "count": 3, "reorder_point": 5}, {"item": "rice", "count": 9, "reorder_point": 5}]


def run(*argv):
    with tempfile.NamedTemporaryFile("w", suffix=".json") as file:
        json.dump(COUNTS, file)
        file.flush()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cli.main([argv[0], file.name, *argv[1:]])
    return out.getvalue()


class CliTest(unittest.TestCase):
    def test_sync(self):
        self.assertEqual(json.loads(run("sync-stock")), {
            "lines": [{"item": "tea", "qty": 3}, {"item": "rice", "qty": 9}], "total": 12})

    def test_low(self):
        self.assertEqual(run("low-stock"), "tea\n")

    def test_export(self):
        self.assertEqual(run("export").splitlines(), ["item,count", "tea,3", "rice,9"])
