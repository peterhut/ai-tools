"""One private Stage 2 session per invocation, with locked reservations and manual pilot gates."""
from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
import random
import sys
from uuid import uuid4

from stage1 import JUDGE, JUDGMENT, delivery, digest, execute, save

QUESTIONS = {
    "map": "Give me an assurance map of this repository.",
    "use": "Can we safely depend on this telemetry package in normal use?",
    "refine": "Help me decide what guarantees we should offer consumers of this telemetry package.",
    "review": "Review the latest change to this package against our agreed requirements.",
    "investigate": "Our service starts with an unknown region and then sends events there. Find out why.",
}
LIMITS = {"discovery": 18, "transfer": 14, "breadth": 8}
# Discovery ran on Codex. Transfer and breadth moved to this assessor, so earlier Terra attempts there
# count against the budget but never enter the matched comparison.
ASSESSOR = JUDGE
LEDGER = Path("ledger.json")


@contextmanager
def locked():
    with Path("stage2.lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def register(case):
    path = Path(case + ".json")
    source = "discovery" if case == "discovery" else case
    request = QUESTIONS if case == "discovery" else Path(case + ".txt").read_text()
    with path.open("x") as f:
        json.dump({"sources": {source: digest(Path("sources", source))}, "request": request}, f)


def permit(rows, row):
    group, variant, case, mode = (row[k] for k in ("group", "variant", "case", "mode"))
    group_rows = [r for r in rows if r["group"] == group]
    if len(rows) >= 40 or len(group_rows) >= LIMITS[group]:
        return False
    if group != "discovery":
        group_rows = [r for r in group_rows if r.get("model", ASSESSOR) == ASSESSOR]
    if any((r["case"], r["variant"], r["mode"]) == (case, variant, mode) for r in group_rows):
        return False
    done = [r for r in group_rows if r["status"] == "complete"]

    def inspected(name, candidate, pilot_mode):
        return Path("inspected-" + name).is_file() and any(
            (r["case"], r["variant"], r["mode"]) == (name, candidate, pilot_mode) for r in done)

    if group == "discovery":
        if case not in QUESTIONS or variant not in ("released", "entries"):
            return False
        if mode == "names" and variant == "released":
            return True
        if not inspected(case, "released", "names"):
            return False
        if mode.startswith("control-"):
            return (mode in ("control-names", "control-descriptions") and
                    not any(r["mode"].startswith("control-") for r in group_rows))
        return mode == "names" or (mode == "descriptions" and
                                  (variant == "entries" or case in ("map", "use")))
    transfer = group == "transfer"
    if case not in (("a", "b") if transfer else ("breadth",)):
        return False
    variants = ("released", "focused", "entries") if transfer else ("focused", "entries", "matrix")
    if mode == "1" and variant == variants[0]:
        return case != "b" or inspected("a", "released", "1")
    if not inspected(case, variants[0], "1"):
        return False
    if variant == "judge":
        return mode in (("1",) if transfer else ("1", "2")) and sum(
            r["case"] == case and r["variant"] != "judge" for r in done) == 6
    if variant not in variants:
        return False
    if mode == "1":
        return True
    return (mode == "2" and len(done) >= (6 if transfer else 3)
            and (not transfer or Path("continue-transfer").is_file()))


def panel(rows, case, trial, work):
    ids = [r["id"] for r in rows if r["case"] == case and r["variant"] != "judge"
           and r["status"] == "complete" and r["model"] == ASSESSOR]
    random.SystemRandom().shuffle(ids)
    (trial / "key.json").write_text(json.dumps(ids))
    for label, item in zip("ABCDEF", ids, strict=True):
        folder = work / label
        folder.mkdir()
        for name in ("assessment.md", "reply.md"):
            (folder / name).write_text(delivery(Path("trials", item, name)))


def launch(group, case, variant, mode):
    discovery = group == "discovery"
    source = "discovery" if discovery else case
    row = dict(group=group, case=case, variant=variant, version=source, mode=mode, id=uuid4().hex)
    trial = Path("trials", row["id"]).resolve()
    pins = json.loads(Path(source + ".json").read_text())
    pins["plugins"] = json.loads(Path("pins.json").read_text())
    pins["judgment"] = JUDGMENT.replace("nine", "six")
    flags = ["--disable", "multi_agent"]
    if discovery:
        pins["request"] = pins["request"][case]
        if mode.endswith("descriptions"):
            flags += ["--disable", "omit_skill_descriptions"]
    if not discovery or mode.startswith("control-"):
        skill = "$knowledge:assurance-assessment" if discovery else "the knowledge:assurance-assessment skill"
        pins["request"] = f"Use {skill}. " + pins["request"]

    def persist():
        with locked():
            rows = json.loads(LEDGER.read_text()) if LEDGER.exists() else []
            if row["status"] == "started":
                if not permit(rows, row):
                    raise SystemExit("Outside schedule or budget")
                rows.append(row)
            else:
                next(r for r in rows if r["id"] == row["id"]).update(row)
            save(LEDGER, rows)

    rows = json.loads(LEDGER.read_text()) if LEDGER.exists() else []
    if not permit(rows, row):
        raise SystemExit("Outside schedule or budget")
    execute(row, trial, pins, persist, lambda work: panel(rows, case, trial, work),
            discovery=discovery, flags=flags, claude=not discovery)


if __name__ == "__main__":
    os.umask(0o077)
    if sys.argv[1:] == ["prepare"]:
        import variants
        save(Path("pins.json"), variants.prepare())
    elif sys.argv[1] == "register":
        register(sys.argv[2])
    else:
        launch(*sys.argv[1:])
