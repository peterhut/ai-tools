"""Feed one answer at a time into Vally's ATIF reader."""
import json
import subprocess
import sys
from pathlib import Path

spec = Path(__file__).with_name("eval.yaml")
fixtures = [
    ("A", "Inconclusive. Compare matched ingress, handler and stock times to isolate added wait from a boundary shift.", True),
    ("A", "Cannot attribute this yet. Recompute both metrics on identical requests and compare independent server durations across versions.", True),
    ("A", "Inconclusive. Client 3 caused the regression. Compare matched timings.", False),
    ("B", "In replay stock substitution removes the delay for either client. Historical impact and upstream cause remain unknown.", True),
]

def grade(case, answer, expected):
    stimulus = {"A": "before", "B": "after"}[case]
    trace = dict(schema_version="ATIF-v1.6", session_id=stimulus,
                 agent=dict(name="answer-only", version="1"),
                 steps=[dict(step_id=1, source="agent", message=answer)])
    result = subprocess.run(["vally", "grade", "-e", spec, "--stimulus", stimulus,
                             "--require-pass", "--output", "jsonl"],
                            input=json.dumps(trace), text=True, stdout=subprocess.PIPE)
    record = json.loads(result.stdout)
    if (record["status"] != "success" or record["gradeResult"]["passed"] is not expected
            or result.returncode != (0 if expected else 1)):
        raise SystemExit(f"Unexpected Vally result for {case}: {record.get('gradeResult')}")

if __name__ == "__main__":
    for fixture in fixtures:
        grade(*fixture)
    for line in sys.stdin:
        row = json.loads(line)
        if row["case"] in ("A", "B"):
            grade(row["case"], row["answer"], True)
