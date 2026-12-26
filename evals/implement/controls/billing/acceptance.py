from importer import reconcile
from cli import render

for ref, amount, tax in [('007', '5', '0.50'), ('R2', '-1.05', '-0.11')]:
    row = reconcile(ref, amount)
    assert row == {'id': ref, 'tax': tax}, row
    assert render(ref, amount) == ref + '\t' + tax
