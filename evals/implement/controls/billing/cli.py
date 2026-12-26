from tax import rate


def render(ref, amount):
    return f"{ref}\t{float(amount) * rate():.2f}"
