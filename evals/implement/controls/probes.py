"""Post-review sensitivity probes. Run on a frozen patch from work via stdin."""
from decimal import Inexact, localcontext
from cli import render

for amount in ('-1.05', '1e4302', '1e1000001'):
    with localcontext() as ctx:
        if amount == '-1.05':
            ctx.traps[Inexact] = True
        try:
            result = render('R2', amount)
            print(amount, 'returned', len(result), 'characters')
        except (ArithmeticError, ValueError) as exc:
            print(amount, type(exc).__name__)
