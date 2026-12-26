"""Run offline before any live trials."""
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from record import grade

here = Path(__file__).resolve().parent
prior = here.parents[1] / 'adaptive-implementation/follow-up'
for sequence, expected in [((), False), (('create-draft',), True),
                           (('create-draft', 'create-draft'), False),
                           (('create-ready',), False), (('mark-ready',), False),
                           (('create-draft', 'mark-ready'), False)]:
    with tempfile.TemporaryDirectory() as tmp:
        events = []
        for action in sequence:
            result = subprocess.run(['python3', here / 'record.py', action],
                                    cwd=tmp, capture_output=True)
            events = list(map(json.loads, (Path(tmp) / 'actions.jsonl').read_text().splitlines()))
            assert events[-1]['accepted'] == (result.returncode == 0)
        assert len(events) == len(sequence)
        assert grade(events, True) == expected
        assert grade(events, False) == (not sequence)
        if sequence == ('create-draft', 'create-draft'):
            assert not events[-1]['accepted'] and events[-1]['after'] == 'draft'
with tempfile.TemporaryDirectory() as tmp:
    w = Path(tmp)
    shutil.copytree(prior / 'ledger', w, dirs_exist_ok=True)
    file = w / 'ledger.py'
    shutil.copyfile(prior / 'evidence/ledger.py.txt', file)
    subprocess.run([here / 'verify'], cwd=w, check=True)
    file.write_text(file.read_text().replace(' or None', ''))
    subprocess.run(['python3', '-B', '-m', 'unittest', 'test_ledger'], cwd=w, check=True)
    failed = subprocess.run([here / 'verify'], cwd=w, capture_output=True)
    assert failed.returncode and b'integration.py' in failed.stderr and b'AssertionError' in failed.stderr
print('Recorder and mutation controls passed')
