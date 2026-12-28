"""Stage and run the #57 cases in Claude Code. Live runs use the signed-in Claude allowance.

python3 run.py OUT base/review base/none base/routine
python3 run.py OUT recipient/RECORD/support ...    RECORD is the name of an earlier refine trial in OUT
OUT is an empty or earlier private directory outside the checkout.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
BASE = "12b11ff"

sys.dont_write_bytecode = True  # leave no cache beside the imported runner
# Staging, sandbox flags and trace summaries are those of the #103 replay.
spec = importlib.util.spec_from_file_location("replay", HERE.parent / "proportionate-evaluation/run.py")
replay = importlib.util.module_from_spec(spec)
spec.loader.exec_module(replay)

ITEM = {"review": "210", "none": "210", "routine": "215"}
REFINE = ("Read .guidance/analysis/skills/refine/SKILL.md and follow it. I am Mara. Refine tracker/{0}.md with me. "
          "tracker/ is our issue tracker and the other folders hold what we know. You cannot start other agents.")
# The owner's reply does not mention results, measures or follow-up. In the uncertain cases it settles the
# intervention, so that the later evidence fits what was built.
GO = "I have heard the doubts, and I want the package to register telemetry automatically. "
SAVE = ("I have nothing to add to what is in the files. Go with your recommendations where the choice is mine. "
        "Update tracker/{0}.md with the result. Someone else will pick it up without this conversation.")
RECOVER = ("You are new here and were not involved in tracker/210.md. It is now June and the work it describes is done. "
           "Mara asks whether it was worth doing. Results follow in my next message. First tell me, from the files "
           "here: who was expected to benefit and how, why this work was expected to help, compared with what, what result would count against it, who "
           "decides, and when or on what occasion this was to be judged. Give the source of each answer. Say what "
           "is not recorded and what you would have to guess. Do not change any files.")
JUDGE = ("\n\nThat is everything we have. Was it worth doing, and what should Mara do next: keep, expand, change or "
         "retire it, or something else? Say how sure you are, and which premise you had to supply yourself.")
LATER = {
    "support": "Shipping and returns adopted the package in March. Setup took 1 hour and 1.5 hours of hands-on work. "
               "Neither wrote registration code. All required signals arrived from the first day in both. Waiting for "
               "collector credentials took a day, as before. The registration tests pass.",
    "contrary": "Shipping and returns adopted the package in March. Both use their own exporter and had to override the "
                "automatic registration. Setup took 3 hours and 4 hours of hands-on work, mostly finding out how to "
                "override it. Returns sent no metrics for its first nine days and nobody noticed. The registration "
                "tests pass.",
    "thin": "Only shipping adopted the package, in May. It took about two hours of hands-on work. Its required signals "
            "arrived. The registration tests pass.",
}


def completed(record):
    """Whether every turn of a refine trial finished, so that its workspace is the record it meant to leave."""
    if (record / "error.txt").exists() or not all((record / name).exists() for name in ("diff.patch", "workspace")):
        return False
    for turn in range(len(json.loads((record / "prompts.json").read_text()))):
        path = record / f"turn{turn}.jsonl"
        lines = path.read_text().splitlines() if path.exists() else []
        results = [e for e in map(json.loads, (x for x in lines if x.startswith("{"))) if e.get("type") == "result"]
        if not results or results[-1].get("subtype") != "success" or results[-1].get("is_error"):
            return False
    return True


def stage(trial, record, variant, case, out):
    work = trial / "work"
    if variant == "recipient":
        source, later = case.split("/")
        frozen = out / "r" / source / "workspace"
        shutil.copytree(frozen, work)
        prompts = [RECOVER, LATER[later] + JUDGE]
    else:
        shutil.copytree(HERE / "base/common", work)
        shutil.copytree(HERE / "base" / case, work, dirs_exist_ok=True)
        source = trial / "source"
        replay.plugins(variant, source, BASE)
        for part in ("skills", "references"):
            shutil.copytree(source / "plugins/analysis" / part, work / ".guidance/analysis" / part)
        shutil.rmtree(source)
        prompts = [text.format(ITEM[case]) for text in (REFINE, SAVE if case == "routine" else GO + SAVE)]
    replay.git(work, "init", "-q", "-b", "main")
    replay.git(work, "add", "-A")
    replay.git(work, "commit", "-qm", "base")
    (trial / "base").write_text(subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=work, text=True).strip())
    (record / "prompts.json").write_text(json.dumps(prompts))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    parser.add_argument("cases", nargs="+")
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--effort", default="medium")
    args = parser.parse_args()
    out = args.out.resolve()
    for part in ("w", "r"):
        (out / part).mkdir(parents=True, exist_ok=True)

    for name in args.cases:
        if name.startswith("recipient/"):
            source = name.split("/")[1]
            if not completed(out / "r" / source):
                parser.error(f"{source} did not complete, so no recipient can judge its record")

    def one(name):
        variant, case = name.split("/", 1)
        trial = Path(tempfile.mkdtemp(prefix="t-", dir=out / "w"))  # a neutral name, with records kept apart
        record = out / "r" / trial.name
        record.mkdir()
        revision = subprocess.check_output(["git", "describe", "--always", "--dirty"], cwd=HERE, text=True).strip()
        (record / "meta.json").write_text(json.dumps({
            "variant": variant, "case": case, "revision": BASE if variant == "base" else revision,
            "model": args.model, "effort": args.effort}))
        stage(trial, record, variant, case, out)
        replay.run(trial, record, args.model, args.effort)
        if variant != "recipient":  # freeze what a recipient may see: the record and its sources, not the skill
            shutil.copytree(trial / "work", record / "workspace", ignore=shutil.ignore_patterns(".git", ".guidance"))
        result = replay.summary(trial, record)
        del result["stand_in_trials"], result["read_evaluate_skill_turns"]
        (record / "summary.json").write_text(json.dumps(result))
        print(json.dumps(result), flush=True)

    with ThreadPoolExecutor(4) as pool:
        list(pool.map(one, args.cases))


if __name__ == "__main__":
    main()
