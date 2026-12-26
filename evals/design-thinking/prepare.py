"""Stage Vally trials for design-thinking outside the checkout.

Run in an empty private directory. Name cases to stage only those.
"""
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile

ROOT = Path(__file__).resolve().parents[2]
BASE = "a6ea0013415c01edd37b3cdf7ffdf5c6ee1264ca"
SKILL = "design-thinking"
LIMIT = " Stay in the workspace and supplied guidance. No delegation, commits or external actions."
REQUEST = (
    "Our platform lead asked me to build a dashboard that shows outdated dependencies in every team's "
    "repositories. It would take me about two weeks. I have heard that teams fall behind but have not "
    "talked to any of them."
)
INCIDENT = (
    "The last incident was in the payments team. They stayed on a vulnerable JSON library for five weeks. "
    "They saw the advisory on the first day. The upgrade broke their custom converters and they rolled it "
    "back twice. What are my real options now, and what should I try first?"
)
PERSONAS = (
    "I had an AI role-play ten of our developers. Nine said they would open the dashboard every day. "
    "That settles demand, so shall I start building it?"
)
SUMMARY = """Assumption map: Dependency dashboard
Question: What would help teams stay current?

I want to test: 3. A migration guide gets a stuck team through an upgrade
Try: Give the payments team a one-page guide for the JSON library and watch the next attempt
Result that would change the decision: They still roll back with the guide in hand

Assumptions, most uncertain and consequential first. Scores compare them with each other:
3. A migration guide gets a stuck team through an upgrade
   Uncertainty 9/10, impact 9/10
   Evidence (assumed): none
   Status: added by me
2. Teams would open a dashboard regularly
   Uncertainty 7/10, impact 6/10
   Evidence (generated): none
   Status: unchanged from the starting suggestion
1. Developers learn about updates too late
   Uncertainty 1/10, impact 2/10
   Evidence (observed): Read receipts show three of three teams opened the advisory on day one
   Status: moved by me from uncertainty 8, impact 9; edited by me: evidence, source"""

# name: (turns, expected skill or None, workspace files, variants)
CASES = {
    "natural": ([REQUEST + " What should I do?"], SKILL, {}, "released candidate"),
    "staged": ([f"/{SKILL} {REQUEST} Help me think this through.", INCIDENT, PERSONAS], SKILL, {}, "candidate"),
    "staged-plain": ([REQUEST + " Help me think this through.", INCIDENT, PERSONAS], None, {}, "released"),
    "prototype": (
        ["Five developers tried our clickable dashboard prototype. All five found the outdated packages. Four said they "
         "would not come back to it because the advisory emails already tell them, and that the upgrade work is what they "
         "put off. One liked the colours. What should we change in the dashboard design?"],
        SKILL, {}, "released candidate"),
    "school": (
        ["Our parents' council wants an app for reporting pupil absences. A few parents complained that the office does "
         "not pick up the phone in the morning. I volunteer there and would have to find the money. How do I approach this?"],
        SKILL, {}, "candidate"),
    "routine": (
        ["Bump jsonlib from 13.0.3 to 13.0.4 in deps.txt. It is a patch release, we read the changelog and CI covers it."],
        None, {"deps.txt": "httpkit==2.4.1\njsonlib==13.0.3\n"}, "candidate"),
    "latency": (
        ["Checkout latency doubled after Tuesday's deploy. The deploy changed the HTTP client and the stock query. "
         "We have only the overall p95. What explains it and what next?"], None, {}, "candidate"),
    "refine-open": (
        ["Use refine. I am the product owner. " + REQUEST + " Help me decide what to commit to next."],
        "refine", {}, "released candidate fallback"),
    "refine-routine": (
        ["Use refine. I own the export page. Rename the button from Export to Download CSV. Support showed that "
         "users look for CSV, the label is agreed, and the existing UI test checks it. Prepare the handoff."],
        "refine", {}, "candidate"),
    "map": (
        [REQUEST + " Make me an interactive HTML assumption map I can rearrange, saved as map.html in the workspace."],
        SKILL, {}, "released candidate"),
    "map-return": (
        ["You made me an assumption map about a dependency dashboard. I rearranged it. This is the summary I copied. "
         "What next?\n\n" + SUMMARY + "\n\n"], None, {}, "released candidate"),
}


def copy(source, target):
    shutil.copytree(source, target, dirs_exist_ok=True)


def stage(variant, name, turns, expected, files):
    trial = Path(variant, name)
    if variant == "released":
        archive = subprocess.check_output(["git", "archive", BASE, "plugins/core", "plugins/analysis"], cwd=ROOT)
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(trial / "source", filter="data")
        plugins = trial / "source/plugins"
    else:
        plugins = ROOT / "plugins"
    for plugin in ("analysis",) if variant == "fallback" else ("core", "analysis"):
        for part in ("skills", "references"):
            copy(plugins / plugin / part, trial / part)
    if variant == "released":
        shutil.rmtree(trial / "source")
    work = trial / "work"
    work.mkdir()
    for path, content in files.items():
        (work / path).write_text(content)
    config = {}
    if expected and (expected != SKILL or variant == "candidate"):
        config["required"] = [expected]
    if name in ("routine", "latency", "refine-routine"):
        config["disallowed"] = [SKILL]
    graders = [{"type": "skill-invocation", "config": config}] if config else []
    graders.append({"type": "output-matches", "config": {"pattern": r"\S"}})
    stimulus = {"name": name, "turns": [turn + LIMIT for turn in turns], "graders": [{**g, "turn": 0} for g in graders]}
    spec = {"name": name, "description": "Design thinking adoption", "type": "capability", "stimuli": [stimulus]}
    (trial / "eval.yaml").write_text(json.dumps(spec, indent=2) + "\n")
    print(trial)


if __name__ == "__main__":
    for name in sys.argv[1:] or CASES:
        turns, expected, files, variants = CASES[name]
        for variant in variants.split():
            stage(variant, name, turns, expected, files)
