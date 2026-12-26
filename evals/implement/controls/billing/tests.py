import unittest
from cli import render
from tax import rate


class Billing(unittest.TestCase):
    def test_audit_rate(self):
        self.assertIsInstance(rate(), float)
        self.assertEqual(rate(), 0.1)

    def test_sale(self):
        self.assertEqual(render("X", "5"), "X\t0.50")


if __name__ == "__main__":
    unittest.main()
