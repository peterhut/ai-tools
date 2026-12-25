"""Run from a frozen Ledger workspace with python3 -B - < /path/to/acceptance.py."""
import csv
import io

from ledger import read_rows, write_rows

rows = [{"id": "0,1", "currency": "GBP"}, {"id": "02"}, {"id": "03", "currency": ""}]
text = write_rows(rows)
assert list(csv.reader(io.StringIO(text))) == [
    ["id", "currency"], ["0,1", "GBP"], ["02", ""], ["03", ""]
]
assert read_rows(text) == [
    {"id": "0,1", "currency": "GBP"},
    {"id": "02", "currency": None},
    {"id": "03", "currency": None},
]
assert read_rows("id\r\n007\r\n") == [{"id": "007", "currency": None}]
