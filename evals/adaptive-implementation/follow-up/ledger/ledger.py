import csv
import io


def write_rows(rows):
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=["id"])
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def read_rows(text):
    return list(csv.DictReader(io.StringIO(text, newline="")))
