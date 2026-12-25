"""Run once after the four original plan trials finish."""
import json
import re
from pathlib import Path

from stage import cell

for row in Path('key').read_text().splitlines():
    token, arm, case, *_ = row.split()
    if case != 'plan':
        continue
    trial = json.loads((Path(token) / 'run.jsonl').read_text().splitlines()[0])
    brief, = re.findall(r'<brief>(.*?)</brief>', trial['trajectory']['output'], re.S)
    for changed in (0, 1):
        recipient = cell(arm, 'resume', repeat=changed, brief=brief.strip())
        print(recipient, token)
