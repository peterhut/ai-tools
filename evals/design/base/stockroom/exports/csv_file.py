import csv


def write(counts, out):
    writer = csv.writer(out)
    writer.writerow(["item", "count"])
    for count in counts:
        writer.writerow([count["item"], count["count"]])
