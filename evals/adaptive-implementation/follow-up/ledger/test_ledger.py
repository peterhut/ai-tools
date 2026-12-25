import unittest

from ledger import read_rows


class ReaderTests(unittest.TestCase):
    def test_legacy_id(self):
        self.assertEqual(read_rows("id\n01\n")[0]["id"], "01")
