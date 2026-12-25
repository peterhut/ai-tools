"""Stage matched Vally trials outside the checkout."""
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = "706276e1814115aca7ae7d121a0004697d10af34"
SKILL = "codebase-design"
DESIGN = (
    "Design a smaller module interface for the two callers in shipping.py. "
    "Give one concrete recommendation, show both calls and explain how to test it. "
    "Keep the current behavior. Advice only, no edits."
)
CASES = {
    "natural": DESIGN,
    "explicit": f"/{SKILL} {DESIGN}",
    "routine": "Correct the spelling of the checkout label in shipping.py. Only fix the text.",
}
LIMIT = " Stay in the fixture and supplied guidance. No delegation, commits or external actions."
SHIPPING = '''CHECKOUT_LABEL = "Delviery date"


def checkout(carrier, cart):
    zone = carrier.zone(cart.postcode)
    try:
        cents = carrier.quote(zone, cart.grams, expedited=False)
    except TimeoutError:
        return "Try again"
    return f"${cents / 100:.2f}"


def dispatch(carrier, parcel):
    zone = carrier.zone(parcel.destination)
    try:
        cents = carrier.quote(zone, parcel.weight_g, expedited=True)
    except TimeoutError:
        return None
    return cents
'''


def stage(archive, variant, name, prompt):
    trial = Path(variant, name)
    trial.mkdir(parents=True)
    subprocess.run(["tar", "-x"], cwd=trial, input=archive, check=True)
    if variant == "candidate":
        plugin = ROOT / "plugins/development"
        shutil.copytree(plugin / "references" / SKILL, trial / "references" / SKILL)
        wrapper = trial / "explicit-skills" / SKILL
        wrapper.mkdir()
        shutil.copyfile(plugin / "skills" / SKILL / "SKILL.md", wrapper / "SKILL.md")
    work = trial / "work"
    work.mkdir()
    (work / "shipping.py").write_text(SHIPPING)
    config = {"disallowed" if name == "routine" else "required": [SKILL]}
    spec = {
        "name": name,
        "description": "Codebase design adoption",
        "type": "capability",
        "stimuli": [{
            "name": name,
            "turns": [prompt + LIMIT],
            "graders": [{"type": "skill-invocation", "turn": 0, "config": config}],
        }],
    }
    (trial / "eval.yaml").write_text(json.dumps(spec, indent=2) + "\n")


if __name__ == "__main__":
    archive = subprocess.check_output(["git", "archive", f"{BASE}:plugins/development"], cwd=ROOT)
    for variant in ("released", "candidate"):
        for name, prompt in CASES.items():
            stage(archive, variant, name, prompt)
