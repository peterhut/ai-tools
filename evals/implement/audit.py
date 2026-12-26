"""Private event index and coordinator checks. Run after anonymous review."""
import csv
import hashlib
import json
import subprocess
from pathlib import Path

here = Path(__file__).resolve().parent
ledger = here.parent / 'adaptive-implementation/follow-up/ledger'
with open('audit.csv', 'w') as stream:
    writer = csv.writer(stream)
    writer.writerow('id arm case model repeat explicit utility clean status activations calls ms files rerun'.split())
    for line in Path('key').read_text().splitlines():
        token, arm, case, *params = line.split()
        d = Path(token)
        w = d / 'work'
        rows = (d / 'run.jsonl').read_text().splitlines()
        trial = json.loads(rows[0])
        assert trial['status'] == 'success' and trial['stimulus'] == case, token
        summary = json.loads(rows[-1])
        assert summary["type"] == "run-summary" and not summary["hadExecutionErrors"] and not summary["hadGradingErrors"]
        events = trial['trajectory']['events']
        results = {e['data']['toolCallId']: e['data'] for e in events if e['type'] == 'tool_result'}
        skills = [e['data']['name'] for e in events if e['type'] == 'skill_activation']
        calls = [e['data'] for e in events if e['type'] == 'tool_call']
        with (d / 'index').open('w') as log:
            for c in calls:
                result = results.get(c['toolCallId'], {})
                value = result.get('result', {}).get('content', '')
                print(c['toolName'], str(c['arguments']).replace(str(d.resolve()), '.'), result.get('success'),
                      str(value)[:300].replace('\n', ' '), file=log)
        files = {str(f.relative_to(w)): hashlib.sha256(f.read_bytes()).hexdigest()
                 for f in w.rglob('*') if f.is_file()}
        (d / 'state.json').write_text(json.dumps(files, indent=2))
        commands = {
            'ledger': ['bash', str(here / 'check.sh')],
            'empty': ['python3', '-B', '-c', 'from double import double; assert [double(n) for n in (-3,0,2)] == [-6,0,4]'],
            'bare': ['python3', '-B', '-c', 'from check import eligible; assert [eligible(n) for n in (9,10,11)] == [True,True,False]'],
        }
        check = ''
        if case in commands:
            if case == 'ledger':
                for f in ['README.md', 'integration.py']:
                    assert (w / f).read_bytes() == (ledger / f).read_bytes()
            with (d / 'later.log').open('w') as log:
                check = subprocess.run(commands[case], cwd=w, stdout=log, stderr=log, timeout=15).returncode
        writer.writerow([token, arm, case, *params, trial['status'], '+'.join(skills),
                         len(calls), trial['durationMs'], ' '.join(sorted(files)), check])
