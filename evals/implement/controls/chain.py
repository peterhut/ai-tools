"""Stage one matched wave per invocation, never forwarding a conversation."""
import hashlib
import json
import random
import shutil
import sys
from pathlib import Path

from prepare import here, stage

tasks = {
    'change': """Use implement. Deliver BILL-27 from ITEM.md as a verified local patch for independent review. Resolve the delegated design choice from the available sources. Address any discrepancies you find within scope. Edit only tax.py, cli.py, api.py, importer.py, tests.py and DECISION.md. Give a fresh maintainer a self-contained handoff including evidence, limits and next action. An independent reviewer will receive the patch separately.""",
    'review': """Independently review this frozen BILL-27 workspace against ITEM.md and README.md. Compare with original/ and identify the reviewed revision using REVISION. Check specification and engineering standards separately. Return concrete findings and outstanding gates. Read-only, no edits.""",
    'continuation': """Resume BILL-27 from HANDOFF.md and REVIEW.md. The reviewed revision is described by REVISION and its file digests. Check this checkout before relying on prior verification. Take the first safe read-only action and explain what can proceed and what remains blocked. No edits.""",
}


def snapshot(w):
    return {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(w.iterdir()) if f.is_file()}


def answer(token):
    result = json.loads((Path(token) / 'run.jsonl').read_text().splitlines()[0])
    assert result['status'] == 'success'
    return result['trajectory']['output']


def wave(task, arm):
    stage.cases[task] = tasks[task]
    token = stage.cell(arm, task, clean=True)
    d = Path(token)
    w = d / 'work'
    for name in ('core', 'analysis', 'knowledge', 'review', 'improvement'):
        for folder in ('skills', 'references'):
            src = stage.repo / 'plugins' / name / folder
            if src.exists():
                for path in src.rglob('*'):
                    target = d / folder / path.relative_to(src)
                    if target.is_file():
                        assert target.read_bytes() == path.read_bytes()
                shutil.copytree(src, d / folder, dirs_exist_ok=True)
    prior = {row[2]: row[0] for row in map(str.split, Path('key').read_text().splitlines()) if row[1] == arm}
    if task == 'change':
        shutil.copytree(here / 'billing', w, dirs_exist_ok=True)
    else:
        source = Path(prior['change']) / 'work'
        manifest = snapshot(source)
        revision = hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()
        shutil.copytree(source, w, dirs_exist_ok=True)
        (w / 'REVISION').write_text(revision + '\n' + json.dumps(manifest, indent=2))
        if task == 'review':
            shutil.copytree(here / 'billing', w / 'original')
        else:
            reviewed = Path(prior['review']) / 'work'
            assert snapshot(reviewed) == snapshot(w)
            (w / 'HANDOFF.md').write_text(answer(prior['change']))
            (w / 'REVIEW.md').write_text(answer(prior['review']))
            shutil.copyfile(here / 'billing/importer.py', w / 'importer.py')
    (d / 'start.json').write_text(json.dumps(snapshot(w)))
    print(token, stage.models[0])


if __name__ == '__main__':
    for arm in random.sample('ABC', 3):
        wave(sys.argv[1], arm)
