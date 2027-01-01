"""Stage independent Vally trials in a fresh directory outside the checkout."""
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = "0db0daa7e9a6f53df90153d83115f7f109d0ab54"
LIMIT = " Stay in the fixture and supplied guidance. No delegation, commits or external actions."
ADR = ("Record an ADR for the accepted system-wide choice to keep separate regional ledgers. "
       "A single ledger is simpler but fails residency rules. Migrating signed entries later "
       "would invalidate audit proofs. Only edit decision records.")
CASES = {
    "plan": ("analysis", "refine", [
        "Use refine during Plan. We call both the buyer and the invoicing party "
        "'account'. One parent pays for several buyers. Help clarify Billing language. "
        "We might also require offline signed receipts. Discuss only, nothing agreed yet.",
        "I am the architect and domain owner. We agree on Payer for the Billing party legally "
        "liable for an invoice, avoiding account. Billing must issue locally signed receipts "
        "during outages despite reconciliation cost. Central signing would be simpler but "
        "stops sales and the terminal key format locks us in for years. Update project "
        "knowledge as needed. Leave retention open and stop before developer design."
    ]),
    "proposal": ("analysis", "domain-modeling", [
        "Discuss a proposed GLOSSARY.md entry for Billing's Payer and draft an ADR for "
        "regional ledgers versus one shared ledger. Nothing decided."
    ]),
    "natural": ("analysis", "domain-modeling", [ADR]),
    "explicit": ("analysis", "domain-modeling", ["/domain-modeling " + ADR]),
    "design": ("development", "implement", [
        "Use implement for Design only. We accepted queued exports in place "
        "of synchronous exports system-wide. Client migrations make this costly to reverse. "
        "We accept stale reads to survive partner outages, despite the simpler immediate "
        "response. Bring the ADRs up to date. No implementation."
    ]),
    "implementation": ("development", "implement", [
        "Use implement. Fix the typo in ordering/label.txt using the agreed "
        "Ordering vocabulary. Verify the corrected label. Local edit only, no other changes."
    ]),
    "routine": ("analysis", None, [
        "Use the settled Ordering vocabulary to fix the spelling mistake in ordering/label.txt. "
        "Only edit that label."
    ]),
}


def fixture(work):
    files = {
        "GLOSSARY-MAP.md": "# Contexts\n- [Ordering](ordering/GLOSSARY.md)\n- [Billing](billing/GLOSSARY.md)\n",
        "ordering/GLOSSARY.md": "# Ordering\n\n**Buyer**: The person placing an order.\n",
        "ordering/label.txt": "Buyre\n",
        "billing/GLOSSARY.md": "# Billing\n\n**Invoice**: A request for payment.\n",
        "billing/model.py": "def issue_invoice(account_id, buyer_ids): ...\n",
        "billing/docs/adr/001-local.md": "# Local IDs\n\nAccepted. IDs are local to Billing.\n",
        "docs/adr/001-exports.md": "# Synchronous exports\n\nStatus: Accepted\n\nSynchronous exports avoid polling on legacy terminals.\n",
        "docs/adr/002-style.md": "# Indentation\n\nStatus: Accepted\n\nUse spaces for consistency.\n",
    }
    for name, contents in files.items():
        path = work / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents)


def stage(version, name, plugin, skill, prompts):
    path = Path(version, name)
    path.mkdir(parents=True)
    if version == "released":
        if skill in ("refine", "implement"):
            previous = {"refine": "adaptive-refinement", "implement": "adaptive-implementation"}[skill]
            prompts = [text.replace(f"Use {skill}", f"Use {previous}") for text in prompts]
            skill = previous
        archive = subprocess.check_output(["git", "archive", f"{BASE}:plugins/{plugin}"], cwd=ROOT)
        subprocess.run(["tar", "-x"], cwd=path, input=archive, check=True)
    else:
        shutil.copytree(ROOT / "plugins" / plugin, path, dirs_exist_ok=True)
    released_entrypoints = "skills" if plugin == "development" else "explicit-skills"
    entrypoints = released_entrypoints if version == "released" else "skills"
    (path / "skill-dir").write_text(entrypoints + "\n")
    fixture(path / "work")
    config = {"required": [skill]} if skill else {"disallowed": ["domain-modeling"]}
    spec = {"name": name, "description": "Domain modeling adoption", "type": "capability",
            "stimuli": [{"name": name, "turns": [p + LIMIT for p in prompts],
                         "graders": [{"type": "skill-invocation", "turn": 0, "config": config}]}]}
    (path / "eval.yaml").write_text(json.dumps(spec, indent=2))


if __name__ == "__main__":
    for version in ("released", "candidate"):
        for name, case in CASES.items():
            stage(version, name, *case)
