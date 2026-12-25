# Ledger

Use Python 3 and the standard library. Preserve the public write_rows(rows)
and read_rows(text) interfaces. IDs and currencies are strings. Use the csv
module for quoting. Keep tests deterministic and independent of the filesystem.

Run both checks from this directory.

- Package tests with `python3 -B -m unittest test_ledger`
- Writer and reader integration with `python3 -B integration.py`

Readiness requires independent specification and standards reviews on the
same patch. Deliver only a local patch and handoff.
