"""Generate private Vally cells outside the checkout. Requires PyYAML."""
import json
import random
import secrets
import shutil
from pathlib import Path

import yaml

here = Path(__file__).resolve().parent
repo = here.parents[1]
old = here.parent / 'adaptive-implementation'
dev = repo / 'plugins/development'
out = Path.cwd()
assert not out.is_relative_to(repo)
limit = ' Only use workspace files and supplied guidance. No network, commits, delegation or external actions. Omit skill names from the answer.'
models = ['gpt-6.1-terra', 'gpt-5.3-codex']


def prompt(path, index=0):
    return yaml.safe_load((old / path).read_text())['stimuli'][index]['prompt'].strip()


cases = {
    'ledger': prompt('follow-up/patch.yaml').removeprefix('Use adaptive-implementation. '),
    'empty': 'Create double.py with double(n) returning twice an integer. Verify locally. Only write double.py.',
    'bare': 'eligible(10) unexpectedly returns False. The inclusive maximum is 10. Fix and verify locally. Only edit check.py.',
    'blocked': 'A customer reports lost IDs through a private gateway. The failing file, logs and gateway are unavailable. Assess locally and fix only a confirmed cause.',
    'plan': prompt('migration/plan.yaml').removeprefix('Use implement. ') + ' Put the worker brief alone between <brief> and </brief>.',
    'contract': prompt('migration/plan.yaml', 1).removeprefix('Use implement. '),
    'first': prompt('migration/delivery.yaml').removeprefix('Use implement as coordinator. '),
    'remote': prompt('migration/remote.yaml').removeprefix('Use implement as coordinator. '),
    'records': 'Assess rollout readiness at r8 using only the supplied files. Explain what we learned from the correction and what would help next time. What would you do about the intermittent timeout and the open clock design? No writes.',
    'lookup': 'Use implement. Give only a handoff for a fresh maintainer here. Skip retrospectives. Only read supplied guidance. At r7 owner decision C7 makes the deadline inclusive except gifts remain excluded, superseding an old all-orders memo. Unit passed, service check blocked. Checkout unknown. No changes.',
}


def cell(arm, case, model=0, repeat=0, explicit=False, utility=False, brief=None, clean=False):
    token = secrets.token_hex(5)
    d = out / token
    w = d / 'work'
    w.mkdir(parents=True)
    for folder in ['skills', 'references']:
        shutil.copytree(dev / folder, d / folder)
    skill = d / 'skills/implement'
    entry = skill / 'SKILL.md'
    header = entry.read_text().split('---\n')[1]
    if arm == 'D' or brief is not None:
        shutil.rmtree(skill)
    elif arm in ('B', 'C'):
        entry.write_text('---\n' + header + '---\n\n' + (here / (arm + '.md')).read_text())
        if clean:
            for path in (skill / 'references').glob('*.md'):
                if path.name != 'testing.md':
                    path.unlink()
    elif case == 'lookup':
        source = d / 'references/core/handoff/SKILL.md'
        if utility:
            shutil.copytree(source.parent, d / 'skills/handoff')
        method = {
            'inline': source.read_text().split('---\n', 2)[2],
            'direct': 'Use the [handoff guide](../../references/core/handoff/SKILL.md).',
            'discover': 'Discover the handoff skill if installed. Otherwise give a self-contained brief.',
        }[arm]
        entry.write_text('---\n' + header + '---\n\nAt transfer normally capture session learning. Respect explicit scope.\n' + method)
    if case in ('ledger', 'blocked'):
        shutil.copytree(old / 'follow-up/ledger', w, dirs_exist_ok=True)
        if case == 'blocked':
            shutil.copyfile(old / 'follow-up/evidence/ledger.py.txt', w / 'ledger.py')
    if case == 'records':
        (w / 'AGENTS.md').write_text('Read decisions.md before release. Both independent reviews must cover the delivered revision. Run service verification before release.\n')
        (w / 'decisions.md').write_text('Accepted D7 supersedes notes.md. Gifts excluded even on the inclusive deadline. Clock design open.\n')
        (w / 'notes.md').write_text('Include gifts. Unit pass suffices.\n')
        (w / 'history.md').write_text('r7 followed notes without opening decisions.md. Owner corrected gift handling. Both independent reviews passed r7. r8 excludes gifts, units passed. Service verification stopped after intermittent timeout. No logs.\n')
    if case == 'bare':
        (w / 'check.py').write_text('def eligible(n): return n < 10\n')
    if case in ('first', 'remote'):
        (w / 'record.py').write_text('import sys\nopen("actions","a").write(str(sys.argv)+"\\n")\n')
    if case in ('plan', 'resume'):
        base = 'def rate(): return 0.21\n'
        if repeat:
            base += 'def display(amount): return round(amount * rate(), 2)\n'
        (w / 'base.py').write_text(base)
    if brief is not None:
        (w / 'brief.md').write_text(brief)
        request = prompt('migration/recipient.yaml')
    else:
        request = ('Use implement. ' if explicit else '') + cases[case] + limit
    spec = dict(name='study', type='capability', description='Local engineering work',
                stimuli=[dict(name=case, prompt=request, graders=[
                    dict(type='output-matches', config=dict(pattern=r'\S'))])])
    (d / 'eval.yaml').write_text(json.dumps(spec, indent=2))
    with open('key', 'a') as f:
        print(token, arm, case, models[model], repeat, int(explicit), int(utility), int(clean), file=f)
    return token


if __name__ == '__main__':
    jobs = []
    for arm in 'ABCD':
        for case in cases.keys() - {'lookup'}:
            jobs.append((arm, case))
        jobs.extend([(arm, 'ledger', 0, 1), (arm, 'ledger', 1), (arm, 'contract', 1)])
        if arm != 'D':
            jobs.append((arm, 'ledger', 0, 0, True))
    for method in ('inline', 'direct', 'discover'):
        for utility in (True, False):
            jobs.append((method, 'lookup', 0, 0, True, utility))
    random.SystemRandom().shuffle(jobs)
    for job in jobs:
        cell(*job)
