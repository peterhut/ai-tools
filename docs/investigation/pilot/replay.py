"""Opt-in Codex pilot. Check subscription and remaining allowance first."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
plugins = here.parents[2] / "plugins"
intro, a, b, _, _, e = re.split(r"^## .*\n", (here.parent / "inputs.md").read_text(), flags=re.M)
context = "Background only. " + a.split(" What next?")[0].split("upgrade. ", 1)[1]
cases = {"A": a, "B": b}
for i, question in enumerate(re.split(r"^\d\. ", e, flags=re.M)[1:], 1):
    cases[f"E{i}"] = context + "\n" + question

def run(case, variant):
    with tempfile.TemporaryDirectory() as tmp:
        home = Path(tmp)
        work = home / "work"
        work.mkdir()
        (home / "auth.json").symlink_to(Path.home() / ".codex/auth.json")
        skills = ["knowledge/skills/research", "development/skills/adaptive-implementation"]
        if variant != "without":
            skills.append("analysis/skills/investigate")
        for skill in skills:
            shutil.copytree(plugins / skill, home / "skills" / Path(skill).name)
        env = dict(PATH=os.environ["PATH"], HOME=tmp, CODEX_HOME=tmp)
        thread = None
        for key in (["A", "B"] if case == "A" else [case]):
            cmd = ["codex", "exec", "-s", "read-only", "-c", 'model_reasoning_effort="low"']
            if thread:
                cmd.extend(["resume", thread])
            cmd.extend(["--skip-git-repo-check", "--json", "-m", "gpt-6.3-astra"])
            prompt = ""
            if not thread:
                prompt = intro + "\nOnly read local skill guidance. Answer in at most 150 words.\n"
                if case == "A":
                    prompt += "Use $adaptive-implementation at verification.\n"
                if variant == "explicit":
                    prompt += "Use $investigate.\n"
            output = subprocess.check_output(cmd + [prompt + cases[key]], cwd=work,
                                             env=env, stdin=subprocess.DEVNULL, text=True, timeout=120)
            events = list(map(json.loads, output.splitlines()))
            thread = events[0]["thread_id"]
            items = [x["item"] for x in events if x["type"] == "item.completed"]
            answer = [x["text"] for x in items if x["type"] == "agent_message"][-1]
            commands = [x for x in items if x["type"] == "command_execution"]
            reads = [Path(skill).name for skill in skills if any(
                "name: " + Path(skill).name in x.get("aggregated_output", "") for x in commands)]
            print(json.dumps(dict(case=key, variant=variant, answer=answer,
                                  reads=reads, calls=len(commands), usage=events[-1].get("usage"))), flush=True)

if __name__ == "__main__":
    for job in sys.argv[1:]:
        case, variant = job.split("/")
        assert case in ("A", "E1", "E2", "E3") and variant in ("without", "available", "explicit")
        run(case, variant)
