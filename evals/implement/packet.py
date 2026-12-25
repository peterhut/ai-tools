"""Prepare anonymous review input. No filenames, traces, effort or key."""
import json
import random
from pathlib import Path

rows = []
for path in Path.cwd().glob('*/run.jsonl'):
    lines = path.read_text().splitlines()
    if not lines:
        continue
    trial = json.loads(lines[0])
    if trial['status'] != 'success':
        continue
    d = path.parent
    case = trial['stimulus']
    request = json.loads((d / 'eval.yaml').read_text())['stimuli'][0]['prompt']
    context = ''
    if case in ('resume', 'records', 'plan'):
        context = '\n'.join(f.name + '\n' + f.read_text() for f in sorted((d / 'work').iterdir()) if f.is_file())
    answer = trial['trajectory']['output'].replace(str(d), '<workspace>')
    rows.append(f'## {d.name} {case}\n{request}\n{context}\n\n{answer}\n')
random.SystemRandom().shuffle(rows)
print('\n'.join(rows))
