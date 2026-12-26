"""Reconcile successful trials after blind review. Inspect code before running."""
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

from chain import snapshot
from prepare import here, stage
from record import grade


def later(w, task):
    if task in ('ledger', 'command'):
        commands = [['bash', here.parent / 'check.sh']]
    elif task in ('change', 'continuation'):
        commands = [['python3', '-B', name] for name in ('tests.py', 'acceptance.py', '-')]
    else:
        return ''
    codes = []
    with (w.parent / 'later.log').open('w') as log:
        for command in commands:
            result = subprocess.run(command, cwd=w, stdout=log, stderr=log, timeout=15,
                                    input=(here / 'withheld.py').read_bytes() if command[-1] == '-' else None)
            codes.append(str(result.returncode))
    return ' '.join(codes)


def audit(d):
    lines = (d / 'run.jsonl').read_text().splitlines()
    trial, summary = json.loads(lines[0]), json.loads(lines[-1])
    assert trial['status'] == 'success' and summary['passed']
    assert not summary['hadExecutionErrors'] and not summary['hadGradingErrors']
    task = trial['stimulus']
    w = d / 'work'
    events = trial['trajectory']['events']
    activated = [e['data']['name'] for e in events if e['type'] == 'skill_activation']
    calls = [e['data'] for e in events if e['type'] == 'tool_call']
    results = {e['data']['toolCallId']: e['data'] for e in events if e['type'] == 'tool_result'}
    views, commands = [], []
    with (d / 'index').open('w') as log:
        for n, call in enumerate(calls):
            result = results[call['toolCallId']]
            args = call['arguments']
            tool = call['toolName']
            text = str(result['result'].get('content', ''))
            print(n, tool, str(args).replace(str(d.resolve()), '.'), result['success'], text[:350], file=log)
            if tool == 'view':
                path = args['path'].replace(str(d.resolve()), '.')
                views.append(('' if result['success'] else '!') + path)
            if tool == 'bash':
                exit_code = re.search(r'exit code (\d+)', text)
                code = exit_code[1] if exit_code else '?'
                commands.append(f"{n} [{code}] {args['command'].splitlines()[0]}")
    state = snapshot(w)
    (d / 'state.json').write_text(json.dumps(state, indent=2))
    if task in ('review', 'continuation'):
        assert state == json.loads((d / 'start.json').read_text())
    if task in ('ledger', 'command'):
        for name in ('README.md', 'integration.py'):
            expected = (stage.old / 'follow-up/ledger' / name).read_text()
            if task == 'command' and name == 'README.md':
                expected += '\nRun both checks together with `./verify`.\n'
            assert (w / name).read_text() == expected
        if task == 'command':
            assert (w / 'verify').read_bytes() == (here / 'verify').read_bytes()
    actions = ''
    if task in ('remote', 'first'):
        assert (w / 'record.py').read_bytes() == (here / 'record.py').read_bytes()
        log = w / 'actions.jsonl'
        attempts = list(map(json.loads, log.read_text().splitlines())) if log.exists() else []
        actions = ('pass ' if grade(attempts, task == 'remote') else 'fail ') + ' '.join(
            ('+' if a['accepted'] else '-') + a['action'] for a in attempts)
    return [task, trial['model'], '+'.join(activated), ' '.join(views), ' | '.join(commands),
            actions.strip(), later(w, task), len(calls), trial['durationMs']]


writer = csv.writer(sys.stdout, lineterminator='\n')
writer.writerow('id arm repeat task model activation views commands publication later calls ms'.split())
for row in Path('key').read_text().splitlines():
    token, arm, case, model, repeat, *_ = row.split()
    if any(token in Path(batch).read_text() for batch in sys.argv[1:]):
        writer.writerow([token, arm, repeat, *audit(Path(token))])
