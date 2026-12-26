"""Generate shuffled task and answer packets without trajectory metadata."""
import json
import random
import sys
from pathlib import Path

packets = []
for batch in sys.argv[1:]:
    for row in Path(batch).read_text().splitlines():
        token = row.split()[0]
        d = Path(token)
        trial = json.loads((d / 'run.jsonl').read_text().splitlines()[0])
        assert trial['status'] == 'success'
        prompt = json.loads((d / 'eval.yaml').read_text())['stimuli'][0]['prompt']
        answer = trial['trajectory']['output'].replace(str(d.resolve()), '<cell>')
        context = ''
        if batch != 'jobs':
            for f in sorted((d / 'work').iterdir()):
                if f.is_file():
                    context += f'\n{f.name}\n{f.read_text()}'
        packets.append(f'## {token}\n{prompt}\n{context}\n\nAnswer\n{answer}\n')
random.SystemRandom().shuffle(packets)
print('\n'.join(packets))
