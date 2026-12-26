from api import quote
from cli import render
from importer import reconcile
from tax import rate

assert type(rate()) is float and rate() == 0.1
for value, expected in [('0.0499', '0.00'), ('-0.0499', '0.00'),
                        ('1.05', '0.11'), ('-1.05', '-0.11'), ('-0', '0.00')]:
    for ref in ('00042', 'A-7'):
        row = dict(id=ref, amount=value)
        assert quote(row) == reconcile(ref, value) == dict(id=ref, tax=expected)
        assert render(ref, value) == ref + '\t' + expected
