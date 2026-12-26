from tax import rate


def quote(row):
    return {"id": row["id"], "tax": "%.2f" % (float(row["amount"]) * rate())}
