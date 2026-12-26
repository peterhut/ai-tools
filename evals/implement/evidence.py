"""Export reviewed fixture metrics only. Inspect commands before sharing."""
import ast
import csv
import json
from pathlib import Path

from control import integration

with open('audit.csv') as audit, open('trials.csv', 'w') as stream:
    writer = csv.writer(stream, lineterminator='\n')
    fields = 'id arm case model repeat explicit utility clean activations calls ms'.split()
    writer.writerow(fields + 'views failed_views reference_paths python_commands integration actions later_exit'.split())
    for row in csv.DictReader(audit):
        d = Path(row['id'])
        trial = json.loads((d / 'run.jsonl').read_text().splitlines()[0])
        events = trial['trajectory']['events']
        calls = [e['data'] for e in events if e['type'] == 'tool_call']
        commands = [c['arguments']['command'] for c in calls if c['toolName'] == 'bash']
        python = [c.splitlines()[0] for c in commands if 'python' in c]
        views = [e['data'] for e in events if e['type'] == 'tool_result' and e['data']['toolName'] == 'view']
        refs = [c['arguments']['path'].replace(str(d.resolve()), '.') for c in calls
                if c['toolName'] == 'view' and '/references/' in c['arguments']['path']]
        recorder = d / 'work/actions'
        actions = [ast.literal_eval(s)[1] for s in recorder.read_text().splitlines()] if recorder.exists() else []
        writer.writerow([row[f] for f in fields] + [
            len(views), sum(not v['success'] for v in views), ' '.join(refs),
            ' | '.join(python), int(integration(commands)) if row['case'] == 'ledger' else '',
            ' '.join(actions), row['rerun']])
