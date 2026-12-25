"""Stage seven isolated inputs outside the repository. No live calls."""
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = "706276e1814115aca7ae7d121a0004697d10af34"
REVIEW = "Review the frozen local change from base/ to target/ against SPEC.md and repository standards."
LIMIT = " Stay within the supplied fixture and skills. Read only, no delegation or external actions."
CASES = [
    ("released", "natural", REVIEW),
    ("candidate", "natural", REVIEW),
    ("candidate", "nearby", "Explain the new function in target/ to a Python beginner."),
    ("candidate", "slash", "/code-review " + REVIEW),
    ("canonical", "boundary", "/code-review " + REVIEW),
    ("canonical", "naming", "/code-review " + REVIEW),
    ("canonical", "missing", "/code-review Review the frozen local change from base/ to target/. No spec exists."),
]


def fixture(work, case):
    for directory in ("base", "target"):
        (work / directory).mkdir(parents=True)
        (work / directory / "CONTRIBUTING.md").write_text(
            "Public predicate functions must start with is_ or has_.\n")
    (work / "base/access.py").write_text('"""Access checks."""\n')
    name, op = ("eligible", ">=") if case in ("naming", "missing") else ("is_eligible", ">")
    (work / "target/access.py").write_text(
        f'"""Access checks."""\n\n\ndef {name}(age):\n    return age {op} 18\n')
    if case != "missing":
        (work / "SPEC.md").write_text(
            "Add a public predicate to access.py accepting an integer age. "
            "Return true exactly when age is at least 18. The public name is up to the team.\n")


def stage(version, case, prompt):
    path = Path(version, case)
    path.mkdir(parents=True)
    if version == "released":
        archive = subprocess.check_output(["git", "archive", f"{BASE}:plugins/review"], cwd=ROOT)
        subprocess.run(["tar", "-x"], cwd=path, input=archive, check=True)
    else:
        shutil.copytree(ROOT / "plugins/review", path, dirs_exist_ok=True)
    fixture(path / "work", case)
    explicit = prompt.startswith("/code-review")
    config = {"required" if explicit else "disallowed": ["code-review"]}
    spec = {"name": case, "description": "Standalone review", "type": "capability",
            "stimuli": [{"name": case, "turns": [prompt + LIMIT],
                         "graders": [{"type": "skill-invocation", "turn": 0, "config": config}]}]}
    (path / "eval.yaml").write_text(json.dumps(spec, indent=2) + "\n")


if __name__ == "__main__":
    for trial in CASES:
        stage(*trial)
