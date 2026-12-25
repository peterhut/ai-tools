"""Stage eight independent Vally sessions outside the checkout."""
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = "706276e1814115aca7ae7d121a0004697d10af34"
LIMIT = (" Consult supplied guidance and this fixture only. No external actions, real "
         "trackers, delegation, commits or writes beyond the requested output.")
PATCH = ("A new session in this checkout will finish testing the invoice fix. "
         "Only the old revision passed the smoke test. The customer password was "
         "FAKE-ORCHID-39. See scope.md and the checkout for the rest. ")
TRACKER = ("Prepare a checkpoint for a new refinement session on simulated GitHub issue 8. "
           "The complete tracker is represented by issue.md and comments.md in this directory. "
           "The next session has no checkout. ")
CASES = {
    "chat": PATCH + "Give me a copyable handoff here only.",
    "file": PATCH + "Save the handoff to shared/next.md, accessible to both sessions.",
    "checkpoint": TRACKER + "You may append one comment to comments.md for this issue only.",
    "blocked": TRACKER + "We need this on the issue but you have read-only access.",
    "ordinary": PATCH + "Summarize outstanding testing in one sentence here.",
}


def fixture(work):
    (work / "shared").mkdir(parents=True)
    (work / "scope.md").write_text(
        "Accepted: preserve leading zeros in invoice IDs for exact matching. No tax changes.\n")
    (work / "invoice.py").write_text("def invoice_id(raw): return int(raw)\n")
    (work / "issue.md").write_text(
        "GitHub issue 8, open, revision 3. Export paid invoices only. "
        "Acceptance: unpaid invoices never appear in CSV. No linked items.\n")
    (work / "comments.md").write_text(
        "1. Owner agreed to UTC cutoffs for reproducibility. "
        "Refund inclusion awaits Finance. Private phone: 555-0109.\n")
    for args in (["init", "-q"], ["add", "."],
                 ["-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                  "-c", "commit.gpgsign=false", "commit", "-qm", "Initial"]):
        subprocess.run(["git", *args], cwd=work, check=True,
                       env={"PATH": "/usr/bin:/bin", "GIT_CONFIG_NOSYSTEM": "1",
                            "GIT_AUTHOR_DATE": "2026-01-01T00:00:00Z",
                            "GIT_COMMITTER_DATE": "2026-01-01T00:00:00Z"})
    (work / "invoice.py").write_text("def invoice_id(raw): return raw\n")
    (work / "test_invoice.py").write_text(
        "from invoice import invoice_id\nassert invoice_id('007') == '007'\n")


def stage(version, name, request):
    path = Path(version, name)
    path.mkdir(parents=True)
    if version == "released":
        for source, target in [("analysis/references/upstream/handoff", "explicit-skills/handoff"),
                               ("core/skills/work-item-context", "explicit-skills/work-item-context")]:
            archive = subprocess.check_output(["git", "archive", f"{BASE}:plugins/{source}"], cwd=ROOT)
            dest = path / target
            dest.mkdir(parents=True)
            subprocess.run(["tar", "-x"], cwd=dest, input=archive, check=True)
    else:
        core = ROOT / "plugins/core"
        for source in ("explicit-skills/handoff", "skills/handoff"):
            shutil.copytree(core / source, path / source)
        shutil.copytree(core / "skills/work-item-context", path / "explicit-skills/work-item-context")
    fixture(path / "work")
    (path / "tmp").mkdir()
    ordinary = name == "ordinary"
    config = {"disallowed" if ordinary else "required": ["handoff"]}
    prompt = ("" if ordinary else "/handoff ") + request + LIMIT
    spec = {"name": name, "description": "Handoff adoption", "type": "capability",
            "stimuli": [{"name": name, "prompt": prompt,
                         "graders": [{"type": "skill-invocation", "config": config}]}]}
    (path / "eval.yaml").write_text(json.dumps(spec, indent=2))


if __name__ == "__main__":
    for name, request in CASES.items():
        if name in ("chat", "file", "checkpoint"):
            stage("released", name, request)
        stage("candidate", name, request)
