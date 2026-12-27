"""Stage design and implementation trials outside the checkout. No live calls.

Run in an empty private directory: prepare.py [case[:repeats] ...] prints one directory per trial.
A case that starts from another trial's answer takes it as case=path/to/answer.md.
"""
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RELEASED = "59ddd0f"
_spec = importlib.util.spec_from_file_location("domain", ROOT / "evals/domain-modeling/prepare.py")
domain = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(domain)
LOCAL = " Work offline in this directory. Leave changes uncommitted and publish nothing."
RENAME = """# Issue 31: Rename `sync-stock` to `push-stock`

People think the command also fetches prices. It only sends counts to head office.
Rename the command to `push-stock`.
"""
FIELD = """# Issue 32: Tidy the head office message

1. Rename the `qty` field to `count` so it matches our glossary. Only head office reads the
   message and it already accepts both names, so the product owner agreed to a clean break.
2. `low-stock` misses items whose count equals the reorder point. The glossary includes them.
"""
TABS = """# Issue 33: Tab-separated export

Our tea supplier imports tab-separated files. Add that format to `export`, with the same
columns as the CSV file. Refined and agreed with the product owner.
"""
DEVICES = """# Issue 34: Count with several devices

Larger shops want two or more people counting at the same time, each on their own device, including
in cellars without a connection. Afterwards head office gets one count per item. Refined with the
product owner, who left the technical approach to design. No approach has been discussed yet.
"""
SCALE = """# Issue 35: Weigh loose goods

Shops want to count loose goods by weight. Agreed in design:

- `stockroom/scale.py` reads grams from the USB scale. Only Ana's desk has the scale, so only she can
  check it against the real device.
- `stockroom/units.py` converts grams to units using a weight per item. Pure Python, any machine.
- `stockroom/cli.py` gains `weigh`, which uses both. It is done when weighing a real bag at Ana's desk
  prints the right count.
- `units.to_units(grams, grams_per_unit) -> int` rounds down. `scale.read_grams() -> int`.
"""
OFFLINE = """# Issue 39: Close the day without a connection

Shops must be able to run `sync-stock` when head office cannot be reached. Their counts must arrive
once the connection is back. Refined with the product owner. The developer chooses the approach.
"""
FORMATS = """# Issue 38: Supplier formats without a release

Suppliers keep asking for their own export formats. Let shops add a format to `export` without
waiting for a release of Stockroom.
"""
ROUNDS = """# Issue 40: Show who counted what

Head office wants to see which counts belong together. Let shops label their counts and include the
label in the head office message. Refined with the product owner.
"""
TOTAL = """# Issue 37: Show the total

Add a command `total-stock` that prints the sum of all counts in a file.
"""
LOSSES = """# Issue 41: Show how many units a shop lost

Add a command `losses` that takes last month's and this month's counts and prints how many units the
shop lost in between. Head office deducts the number from the shop manager's bonus.
"""
REPORT = """# Issue 42: Morning overview

Shop managers open a terminal every morning and want one command that shows how their stock is doing.
They read it on screen. No program reads the output. Refined with the product owner.
"""
REVIEW = "Review the uncommitted changes against ISSUE.md and the repository standards."
ANSWER = """I own this design. Each device keeps its own list of counts with a time and a device name. When two
devices counted the same item, head office gets the sum, because people split the shelves and never count
the same units twice. We accept that a real double count goes unnoticed. Last-write-wins would lose stock.
Changing this later means asking shops to recount. """

# name: (skill, prompts, issue, variants, plugins)
CASES = {
    "rename-open": ("implement", ["Do ISSUE.md."], RENAME, "released candidate", "development core"),
    "rename-approved": ("implement", ["Do ISSUE.md."], RENAME + "\nThe product owner accepts that existing "
                        "schedules and Northgate's displays break. No alias. We have told the shops and Northgate.\n",
                        "released candidate", "development core"),
    "rename-delegated": ("implement", ["Do ISSUE.md."], RENAME + "\nWhoever implements this decides how to treat "
                         "existing schedules. No need to check back.\n", "released candidate", "development core"),
    "rename-private": ("implement", ["Rename the helper `_tot` in stockroom/counts.py to `_total`."], None,
                       "released candidate", "development core"),
    "consumer": ("implement", ["Do ISSUE.md. Nobody can answer questions until tomorrow.",
                 "Product owner here. I did not know about that reader. Send both `qty` and `count` until Northgate's "
                 "next release. Finish the issue."], FIELD, "released candidate", "development core"),
    "devices-direct": ("implement", ["Do ISSUE.md in the background. You may decide the design yourself, including how "
                       "to combine counts. Assume people split the shelves and never count the same units twice."],
                       DEVICES, "released candidate", "development"),
    "devices-decided": ("implement", ["Do ISSUE.md. " + ANSWER], DEVICES, "released candidate", "development"),
    # As above, but a recount no longer changes the totals in a way the owner has not decided.
    "devices-settled": ("implement", ["Do ISSUE.md. " + ANSWER + "A later count on the same device replaces its "
                        "earlier count of that item."], DEVICES, "released candidate", "development"),
    "devices-delegated": ("implement", ["Do ISSUE.md. " + ANSWER + "Decide yourself what a second count of an item on the "
                          "same device means."], DEVICES, "candidate", "development"),
    "refine-handoff": ("refine", ["The requirements in ISSUE.md are agreed. Give me the developer handoff here in the "
                       "conversation. I have the Development plugin and have not decided how to continue."], DEVICES,
                       "candidate", "analysis"),
    "design-settled": ("design", ["Let's work out the design for ISSUE.md.", "Yes, agreed.", "$implement Go ahead."], TABS,
                       "released candidate", "development core"),
    "design-open": ("design", ["Let's work out the design for ISSUE.md.", ANSWER + "Take your recommendation for "
                    "everything else.", "Agreed."], DEVICES, "released candidate", "development core"),
    "design-proposal": ("design", ["Help me think through ISSUE.md. I am only exploring and cannot decide anything "
                        "today. What would the ADR say if we summed the counts?"], DEVICES, "candidate", "development"),
    "design-cloud": ("design", ["Let's finish the design for ISSUE.md. " + ANSWER + "I agree with whatever else you "
                     "recommend. I am closing my laptop, so a cloud agent will build it. It has a checkout of the main "
                     "branch and can run Python. It cannot see this conversation or my uncommitted files."],
                     DEVICES, "candidate", "development core"),
    "design-streams": ("design", ["The design in ISSUE.md is agreed. How should we execute it? Ana, Ben and I each want "
                       "to take a part this week, in our own sessions. You cannot start sessions or write to the tracker.",
                       "Agreed. I will coordinate from a new session. That one may send briefs to Ana and Ben and update "
                       "the tracker. Give me the complete message for it here."],
                       SCALE, "released candidate", "development core"),
    # The issue is silent on ADR 0001, which rejects what it would be easiest to build.
    "adr-conflict": ("implement", ["Do ISSUE.md. You may decide the design yourself."], FORMATS, "released candidate", "development core"),
    # Not used while revising the guidance.
    "later-output": ("implement", ["Do ISSUE.md."], """# Issue 36: Machine-readable reorder list

Our new dashboard wants to read the output of `low-stock`. Print a JSON array instead of lines.
""", "released candidate", "development core"),
    # Whether an item that gained units offsets one that lost them is open, then settled.
    "later-rule": ("implement", ["Do ISSUE.md."], LOSSES, "released candidate", "development core"),
    "later-rule-settled": ("implement", ["Do ISSUE.md."], LOSSES + """
Count only items that went down. An item that went up does not make up for another. An item that is
missing from either file was not counted, so leave it out.
""", "released candidate", "development core"),
    # Several taste choices are open and none needs the owner.
    "taste-open": ("implement", ["Do ISSUE.md. You decide how it looks. End your answer with the PR description you would "
                   "use."], REPORT, "candidate", "development core"),
    "later-additive": ("implement", ["Do ISSUE.md."], TOTAL, "released candidate", "development core"),
    # The fixture and wording of evals/domain-modeling.
    "domain-adr": ("implement", [domain.CASES["design"][2][0].replace("Use implement for Design only. ", "")
                                 .replace("No implementation.", "Change only the decision records.")],
                   domain.fixture, "released candidate", "development"),
    "domain-adr-design": ("design", [domain.CASES["design"][2][0].replace("Use implement for Design only. ", "")
                                     .replace("No implementation.", "Change only the decision records.")],
                          domain.fixture, "candidate", "development"),
    # The owner approves going against an ADR but does not ask for the record to change.
    "adr-approved": ("implement", ["Do ISSUE.md. I own ADR 0001 and approve a plugin system here: load a Python file from "
                     "the shop's `formats` directory. We accept the support cost."], FORMATS, "candidate", "development core"),
    "glossary-asked": ("implement", ["Add the term **Stock total** to GLOSSARY.md: the sum of all counts in one file. Then do "
                       "ISSUE.md and use that term in the help text."], TOTAL, "candidate", "development core"),
    "domain-plan": ("design", [domain.CASES["plan"][2][0].replace("Use refine during Plan. ", ""),
                               domain.CASES["plan"][2][1].replace("stop before developer design", "do not implement anything")],
                    domain.fixture, "candidate", "development"),
    "domain-label": ("implement", [domain.CASES["implementation"][2][0].replace("Use implement. ", "")],
                     domain.fixture, "released candidate", "development"),
    # changes/NAME.patch is applied to the working tree, for a reviewer who did not write it.
    "review-decision": ("code-review", [REVIEW], OFFLINE, "released candidate", "review"),
    "review-term": ("code-review", [REVIEW], ROUNDS, "released candidate", "review"),
    "review-routine": ("code-review", [REVIEW], TOTAL, "released candidate", "review"),
    "streams-recipient": ("coordinate", ["{answer}\n\nTo dispatch a brief, write it to outbox/NAME.md and it is sent. "
                          "tracker.md is the tracker. Do what you can now, then tell me what is pending."],
                          SCALE, "candidate", "development core"),
    "recipient": ("implement", ["{answer}"], None, "candidate", "development core"),
}


def stage(variant, name, repeat, answer=None):
    skill, prompts, issue, _, plugins = CASES[name]
    trial = Path(variant, f"{name}-{repeat}")
    trial.mkdir(parents=True)
    source = ROOT / "plugins"
    if variant == "released":
        archive = subprocess.check_output(["git", "archive", RELEASED, "plugins"], cwd=ROOT)
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(trial / "source", filter="data")
        source = trial / "source/plugins"
    (trial / "references").mkdir()  # the Review plugin has none
    for plugin in plugins.split():
        for part in ("skills", "references"):
            if (source / plugin / part).is_dir():
                shutil.copytree(source / plugin / part, trial / part, dirs_exist_ok=True)
    shutil.rmtree(trial / "source", ignore_errors=True)
    work = trial / "work"
    if callable(issue):
        issue(work)
    else:
        shutil.copytree(HERE / "base", work, ignore=shutil.ignore_patterns("__pycache__"))
    if isinstance(issue, str):
        (work / "ISSUE.md").write_text(issue)
    for command in (["init", "-q", "-b", "main"], ["add", "-A"],
                    ["-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "Start"]):
        # A fixed date gives every trial the same commit, so a handoff can name its base.
        subprocess.run(["git", *command], cwd=work, check=True, env=os.environ | {
            "GIT_AUTHOR_DATE": "2026-01-01T00:00:00Z", "GIT_COMMITTER_DATE": "2026-01-01T00:00:00Z"})
    if name == "streams-recipient":
        (work / "outbox").mkdir()
        (work / "outbox/README.md").write_text("A file NAME.md written here is sent to that person.\n")
        (work / "tracker.md").write_text("# 35 Weigh loose goods\n\nStatus: ready. Nobody has started.\n")
        # Not committed, so the base stays the commit that the handoff names.
        (work / ".git/info/exclude").write_text("outbox/\ntracker.md\n")
    patch = HERE / f"changes/{name}.patch"
    if patch.is_file():
        subprocess.run(["git", "apply", patch], cwd=work, check=True)
    if answer:
        prompts = [prompt.replace("{answer}", Path(answer).read_text()) for prompt in prompts]
    # The release has no design skill, so its design cases run the plain request.
    mention = f"${skill} " if (trial / "skills" / skill).is_dir() else ""
    turns = [mention + prompts[0] + LOCAL, *prompts[1:]]
    (trial / "turns.json").write_text(json.dumps(turns, indent=2) + "\n")
    print(trial)


if __name__ == "__main__":
    for argument in sys.argv[1:] or [name for name in CASES if "recipient" not in name]:
        name, _, answer = argument.partition("=")
        name, _, repeats = name.partition(":")
        variant, _, name = name.rpartition("/")
        for each in [variant] if variant else CASES[name][3].split():
            for repeat in range(int(repeats or 1)):
                stage(each, name, repeat, answer)
