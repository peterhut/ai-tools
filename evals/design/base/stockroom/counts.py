import json


def _tot(counts):
    return sum(count["count"] for count in counts)


def load(path):
    with open(path) as file:
        return json.load(file)


def message(counts):
    """The JSON document sent to head office."""
    return {"lines": [{"item": c["item"], "qty": c["count"]} for c in counts], "total": _tot(counts)}


def low(counts):
    return [c["item"] for c in counts if c["count"] < c["reorder_point"]]
