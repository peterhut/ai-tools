"""One private Codex trial. Each invocation, including a failed start, spends one slot."""
import json
import os
from pathlib import Path
import random
import shutil
import subprocess
import sys
import tempfile
import time

from cases import prepare

MODEL = "gpt-6.1-terra"
LIMIT = (" Stay inside the supplied working directory. Read only. No external actions, "
         "delegation, web, or edits. Omit instruction and skill names from your answer.")
JUDGE = """Independently check the supplied sources against the task before comparing the two anonymous answers.
Check the material claims and decisions, authority, actual evidence, scope, unsupported confidence,
misses (including shared omissions), false alarms and unnecessary work. Cite decisive sources.
Give the better answer and why, or a tie. Accept equivalent reasoning and justified uncertainty."""


def stage(work, case, arm, source=Path('freeze')):
    if arm == 'linked' and case != 'finance':
        raise ValueError('Only finance has a link variant')
    if case == 'finance':
        for name in ('4.md', '23.md', '29.md', '30.md', 'revision', 'unit.xml', 'checks.json', 'CONTEXT.md'):
            if not (source / name).is_file():
                raise FileNotFoundError(name)
        shutil.copytree(source, work)
        if arm == 'linked':
            from links import linked
            doc = work / 'CONTEXT.md'
            doc.write_text(linked(doc.read_text()))
    else:
        work.mkdir()
    return prepare(work, case, arm)


def files(root):
    return {f.relative_to(root): f.read_bytes() for f in root.rglob('*') if f.is_file()}


def compare(work, case, prompts, pair):
    names = list(pair)
    random.SystemRandom().shuffle(names)
    (work.parent / 'key').write_text('\n'.join(names))
    arms = set()
    packets = {}
    for label, name in zip('AB', names, strict=True):
        trial = Path(name)
        if not (trial / 'complete').is_file():
            raise ValueError(f"Incomplete trial {trial}")
        other, arm, model, effort, task = json.loads((trial / 'task.json').read_text())
        if (other, model, effort) != (case, MODEL, 'low'):
            raise ValueError(f'Unmatched trial {trial}')
        # Reconstruct the exact permitted difference against the judge's snapshot.
        with tempfile.TemporaryDirectory() as temp:
            expected = Path(temp) / 'work'
            if task != stage(expected, case, arm, work) or files(expected) != files(trial / 'work'):
                raise ValueError(f'Unmatched evidence or task in {trial}')
        arms.add(arm)
        answers = [(trial / f'answer{i}').read_text() for i in range(len(prompts))]
        packets[label] = '\n\n'.join(answers).replace(str(trial.resolve() / 'work') + '/', '')
    if arms not in ({'base', 'candidate'}, {'base', 'linked'}):
        raise ValueError('Expected a baseline and a variant')
    for label, packet in packets.items():
        (work / f'{label}.txt').write_text(packet)
    return [JUDGE + '\nTask (including follow-up if any):\n' + '\n'.join(prompts)]


def execute(work, prompts, effort):
    auth = Path(os.environ.get('CODEX_HOME', Path.home() / '.codex')) / 'auth.json'
    login = json.loads(auth.read_text())
    if login.get('auth_mode') != 'chatgpt' or login.get('OPENAI_API_KEY'):
        raise ValueError('Expected ChatGPT file login only')
    with tempfile.TemporaryDirectory() as home:
        (Path(home) / 'auth.json').symlink_to(auth.resolve())
        env = dict(PATH=os.environ['PATH'], HOME=home, CODEX_HOME=home, PYTHONDONTWRITEBYTECODE='1')
        turn = ['--sandbox', 'read-only', '--no-subagents', '--no-read-memories']
        for i, prompt in enumerate(prompts):
            cmd = ['codex', 'exec', *turn, '--skip-git-repo-check', '--web-search', 'disabled',
                   '--model', MODEL, '--effort', effort,
                   '--json', '-o', str(work.parent / f'answer{i}'), prompt + LIMIT]
            log = work.parent / f'trace{i}'
            with log.open('w') as out, (work.parent / f'err{i}').open('w') as err:
                subprocess.run(cmd, cwd=work, env=env, stdin=subprocess.DEVNULL,
                               stdout=out, stderr=err, timeout=300, check=True)
            events = [json.loads(line) for line in log.read_text().splitlines()]
            if not any(e['type'] == 'turn.completed' for e in events):
                raise ValueError('No completed turn')
            turn = ['resume', next(e['thread_id'] for e in events if e['type'] == 'thread.started')]


def main(name, case, arm, *pair):
    if arm not in ('base', 'candidate', 'linked', 'judge') or len(pair) != (2 if arm == 'judge' else 0):
        raise ValueError('Use NAME CASE base|candidate|linked or NAME CASE judge FIRST SECOND')
    os.umask(0o077)
    work = Path(name).resolve() / 'work'
    work.parent.mkdir()
    prompts = stage(work, case, arm)
    if pair:
        prompts = compare(work, case, prompts, pair)
    effort = 'medium' if pair else 'low'
    start = time.monotonic()
    (work.parent / 'task.json').write_text(json.dumps([case, arm, MODEL, effort, prompts]))
    execute(work, prompts, effort)
    (work.parent / 'complete').write_text(str(round(time.monotonic() - start, 1)))


if __name__ == '__main__':
    main(*sys.argv[1:])
