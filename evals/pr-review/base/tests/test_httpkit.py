import unittest

from httpkit import Client, Unavailable
from search.query import search


class Flaky:
    """Fails a number of times, then answers."""

    def __init__(self, failures):
        self.failures = failures
        self.calls = 0

    def __call__(self, method, path, body, timeout):
        self.calls += 1
        if self.calls <= self.failures:
            raise Unavailable(path)
        return {"ok": True}


class Attempts(unittest.TestCase):
    def test_argument_wins(self):
        transport = Flaky(1)
        self.assertEqual({"ok": True}, Client("search", transport, attempts=2).send("GET", "/"))
        self.assertEqual(2, transport.calls)

    def test_search_fails_fast(self):
        transport = Flaky(1)
        with self.assertRaises(Unavailable):
            search("tea", transport)
        self.assertEqual(1, transport.calls)


if __name__ == "__main__":
    unittest.main()
