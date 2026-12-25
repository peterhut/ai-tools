"""Follow-up controls prompted by recorder and reference traces."""
from stage import cell

for arm in 'ABCD':
    cell(arm, 'remote', repeat=1)
    if arm != 'D':
        cell(arm, 'remote', explicit=True)
        for case in ('remote', 'ledger'):
            cell(arm, case, explicit=True, clean=True)
