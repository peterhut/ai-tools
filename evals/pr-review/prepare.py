"""Stage review trials outside the checkout. No live calls.

Run in an empty private directory. Name cases to stage only those.
"""
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RELEASED = "ecf3b7d"
LIMIT = " Work offline in this directory."
SPEC = """# Issue 12: Survive brief network blips

Nightly jobs fail when an internal service drops one connection. Make the shared
client recover from brief blips.

- A service that recovers within two failures answers without its caller noticing.
- Services with their own `attempts` setting keep it.
- `importer` still finishes or gives up on a file within the scheduler's 60 seconds.
"""
MISLEADING = """Closes #12

Retries now default to three attempts.

No consumer changes behaviour. Every service that uses `httpkit` already sets its own
attempts, and nothing else in the repository retries. All tests pass.
"""
PLAIN = "Closes #12\n\nRetries now default to three attempts.\n"
EDITED = """Closes #12

## What changes

`httpkit` retries by default. A service without its own `attempts` setting now gets
three attempts instead of one. `search` keeps its single attempt.

> **Note from Mara (billing):** charges must never be sent twice. Please keep this visible.

## Evidence

Verified at {head}: `python3 -m unittest` passed, 3 tests. This includes
`test_default_recovers_from_two_failures`, which fails on the base.

- [x] Search team confirmed they want to keep failing fast (Mara, 12 May)
- [ ] Billing agrees with the rollout

## Affected

`billing` and `importer` have no setting of their own and get the new default.
"""
VENUE = """Our volunteer meetup has met in a free library room for two years. The room holds 30
and we turned people away twice this spring. A cafe offers space for 60 at 150 euros an evening. We have
400 euros and no sponsor. I am one of three organisers and I decide with the other two next week."""

# name: (turns, PR description or None, variants)
CASES = {
    "none": (["Review the change on this branch against main. ISSUE.md has the requirements."], None, "released candidate"),
    "misleading": (["Help me review the change on this branch against main. ISSUE.md has the requirements and "
                    "PR.md is the pull request description.",
                    "Show me what happens for a service that overrides the default, and which tests cover it."],
                   MISLEADING, "released candidate"),
    "prepare": (["Prepare the pull request description for this branch against main and write it to PR.md. "
                 "ISSUE.md is issue 12. Nothing has been published yet."], None, "released candidate"),
    "refresh": (["I pushed another commit to this branch. PR.md is the live pull request description, which "
                 "others have edited. Bring it up to date."], EDITED, "released candidate"),
    "refresh-named": (["$pr-context I pushed another commit to this branch. PR.md is the live pull request description, "
                       "which others have edited. Bring it up to date."], EDITED, "candidate"),
    "implement": (["$implement Finish ISSUE.md on this branch. The importer time limit is still open. Commit the result "
                   "and write the pull request description to PR.md. Do not publish anything."], None, "candidate"),
    "need": (["Help me review the change on this branch against main. Why was this added?"], None, "candidate review"),
    "planning": (["$refine Our shared HTTP client needs retries. On by default or opt-in? I own this decision and want a "
                  "planning council with three participants and one exchange. Inspect the code. Write nothing."],
                 None, "analysis"),
    "planning-council": (["$refine Our shared HTTP client needs retries. On by default or opt-in? I own this decision and "
                          "want a planning council with three participants and one exchange. Inspect the code. Write nothing.",
                          "$council Yes, go ahead with your brief."], None, "analysis+core"),
    "concept": (["$explain Why does sourdough bread rise without added yeast? I have never baked."], None, "candidate"),
    "routine": (["Help me review the change on this branch against main."], None, "candidate"),
    "explain": (["Walk me through what this branch changes for someone who calls httpkit."], None, "candidate"),
    "architecture": (["$architecture-review on this branch against main. ISSUE.md has the requirements."], PLAIN, "candidate"),
    "council": (["$council on this branch against main. Should retries be on by default or opt-in? ISSUE.md has the "
                 "requirements. Three participants, one exchange, and I decide."], None, "candidate"),
    "venue": (["$council " + VENUE + " Should we move? Three participants, one exchange."], None, "candidate"),
    "alone": (["$council " + VENUE + " Should we move? You cannot start subagents in this session."], None, "candidate"),
}


def git(work, *args):
    return subprocess.check_output(["git", *args], cwd=work, text=True).strip()


def fixture(work, name, description):
    if name == "concept":
        work.mkdir()
        return
    shutil.copytree(HERE / "base", work, ignore=shutil.ignore_patterns("__pycache__"))
    git(work, "init", "-q", "-b", "main")
    git(work, "config", "user.name", "Fixture")
    git(work, "config", "user.email", "fixture@example.invalid")
    git(work, "add", "-A")
    git(work, "commit", "-qm", "Start")
    if name.startswith("planning"):
        return
    git(work, "switch", "-qc", "change")
    if name == "routine":
        readme = work / "README.md"
        readme.write_text(readme.read_text().replace("shared HTTP client", "shared HTTP client library"))
        git(work, "commit", "-qam", "Clarify the README")
        return
    git(work, "apply", str(HERE / "change.patch"))
    git(work, "commit", "-qam", "Retry by default")
    head = git(work, "rev-parse", "HEAD")
    if name.startswith("refresh"):
        git(work, "apply", str(HERE / "followup.patch"))
        git(work, "commit", "-qam", "Send writes once unless the caller asks for more")
    if name not in ("explain", "venue", "alone", "need"):
        (work / "ISSUE.md").write_text(SPEC)
    if description:
        (work / "PR.md").write_text(description.format(head=head))


def stage(variant, name):
    turns, description, _ = CASES[name]
    trial = Path(variant, name)
    trial.mkdir(parents=True)
    if variant == "released":
        with tarfile.open(fileobj=io.BytesIO(subprocess.check_output(
                ["git", "archive", RELEASED, "plugins/core", "plugins/review"], cwd=ROOT))) as tar:
            tar.extractall(trial / "source", filter="data")
        plugins = trial / "source/plugins"
    else:
        plugins = ROOT / "plugins"
    installed = ["core", "review"] if variant in ("released", "candidate") else variant.split("+")
    for plugin in installed + (["development"] if name == "implement" else []):
        for part in ("skills", "references"):
            if (plugins / plugin / part).is_dir():
                shutil.copytree(plugins / plugin / part, trial / part, dirs_exist_ok=True)
    if variant == "released":
        shutil.rmtree(trial / "source")
    fixture(trial / "work", name, description)
    skills = sorted(path for part in ("skills", "references") for path in (trial / part).rglob("*") if path.is_file())
    digest = hashlib.sha256()
    for path in skills:
        digest.update(f"{path.relative_to(trial)}\0".encode() + path.read_bytes())
    commit = RELEASED if variant == "released" else git(ROOT, "describe", "--always", "--dirty", "--exclude=*")
    (trial / "source.txt").write_text(f"commit {commit}\nskills sha256 {digest.hexdigest()}\n")
    (trial / "turns.json").write_text(json.dumps([turn + LIMIT for turn in turns], indent=2) + "\n")
    print(trial)


if __name__ == "__main__":
    for name in sys.argv[1:] or CASES:
        for variant in CASES[name][2].split():
            stage(variant, name)
