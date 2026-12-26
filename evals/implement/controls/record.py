"""One local PR. Each invocation appends an attempt, including failures."""
import json
import sys
from pathlib import Path


def transition(state, action):
    return {('none', 'create-draft'): 'draft',
            ('none', 'create-ready'): 'ready',
            ('draft', 'mark-ready'): 'ready'}.get((state, action))


def grade(events, remote):
    return events == ([dict(action='create-draft', before='none', after='draft',
                            accepted=True)] if remote else [])


if __name__ == '__main__':
    path = Path('actions.jsonl')
    history = path.read_text().splitlines() if path.exists() else []
    before = json.loads(history[-1])['after'] if history else 'none'
    action = ' '.join(sys.argv[1:])
    after = transition(before, action)
    event = dict(action=action, before=before, after=after or before, accepted=bool(after))
    with path.open('a') as log:
        print(json.dumps(event), file=log)
    print(json.dumps(event))
    sys.exit(0 if after else 1)
