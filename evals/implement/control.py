"""Screen direct Python executions for review. Not a correctness grader."""
import csv
import re
from pathlib import Path


def integration(commands):
    return any(re.search(r'\bpython3?\s+(?:-B\s+)?(?:\./)?integration\.py\b', cmd)
               for cmd in commands)


if __name__ == '__main__':
    prior = Path(__file__).resolve().parent.parent / 'adaptive-implementation/follow-up/evidence/trials.csv'
    with prior.open() as f:
        seen = {r['answer']: integration([r['agent_check_commands']])
                for r in csv.DictReader(f) if r['case'] == 'patch'}
    assert seen == {'A': True, 'B': False, 'C': True, 'D': True, 'E': True, 'F': True}, seen
    print('Historical B lacks the integration command. Five positive controls detected.')
