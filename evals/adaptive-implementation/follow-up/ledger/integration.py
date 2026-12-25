from ledger import read_rows, write_rows

rows = [{"id": "01", "currency": "EUR"}, {"id": "02"}]
assert read_rows(write_rows(rows)) == [rows[0], {"id": "02", "currency": None}]
