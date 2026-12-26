from api import quote


def reconcile(ref, amount):
    key = str(int(ref)) if ref.isdecimal() else ref
    return quote({"id": key, "amount": amount})
