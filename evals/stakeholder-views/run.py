"""Install plugin variants, run one Codex subject or one Sonnet judge per call, in a private directory.

  run.py install VARIANT                today, light, prescriptive or no-next (light without the
                                        guide's step past the boundary)
  run.py subject NAME VARIANT CASE [PRIOR]
                                        CASE comes from cases.json. PRIOR commits what that
                                        trial delivered at the case's "prior" path. Set NAMES_ONLY=1 to keep
                                        Codex's default of listing skills without descriptions.
  run.py judge NAME CASE SUBJECT...     judges anonymous answers side by side. Join subjects
                                        with + to judge them together as one answer.
"""
import json
import os
from pathlib import Path
import random
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
BASE = "5d1e9af"
SUBJECT, JUDGE = "gpt-6.1-terra", "claude-sonnet-5-6"
PLUGINS = ("analysis", "development", "review", "core", "knowledge", "improvement", "visualisation")
GUIDANCE = "plugins/knowledge/references/stakeholder-views"
QUESTION = """Judge anonymous answers to one request. The repository they describe is in source/, with GitHub
records in source/records/. Each answer is a folder with a reply and any files it delivered.
Check the sources yourself before comparing. For each answer list, with evidence:
1. Material facts, exceptions or conflicts it misses, including any that all answers miss.
2. Claims the sources do not support, and confidence they do not justify.
3. Wrong, vague or unfollowable source references. Check at least five per answer.
4. Filler: empty rows, repetition and sections that do not help the reader named in the task.
Then say how easily that reader could find the decisive exceptions, rank the answers and give the reason.
Allow ties. Treat equally valid structure and justified uncertainty as correct. Length is not quality."""


def codex(home, *args, **kwargs):
    env = {"PATH": os.environ["PATH"], "HOME": str(home), "CODEX_HOME": str(home),
           "TMPDIR": str(home.parent / "tmp"), "PYTHONDONTWRITEBYTECODE": "1"}
    return subprocess.run(["codex", *args], env=env, stdin=subprocess.DEVNULL, check=True, **kwargs)


def install(variant):
    market, home = Path("market", variant).resolve(), Path("homes", variant).resolve()
    market.mkdir(parents=True)
    home.mkdir(parents=True)
    if variant == "today":
        archive = subprocess.check_output(["git", "-C", ROOT, "archive", BASE, "plugins", ".agents"])
        subprocess.run(["tar", "-x"], input=archive, cwd=market, check=True)
    else:
        shutil.copytree(ROOT / "plugins", market / "plugins")
        shutil.copytree(ROOT / ".agents", market / ".agents")
    if variant == "prescriptive":
        shutil.copyfile(Path(__file__).parent / "prescriptive/viewpoints.md",
                        market / GUIDANCE / "viewpoints.md")
    if variant == "no-next":
        guide = market / GUIDANCE / "guide.md"
        lines = guide.read_text().splitlines(keepends=True)
        kept = [line for line in lines if not line.startswith("**Follow the using system past the boundary.**")]
        if len(kept) != len(lines) - 1:
            sys.exit("Expected one step past the boundary")
        guide.write_text("".join(kept))
    codex(home, "plugin", "marketplace", "add", str(market))
    for plugin in PLUGINS:
        codex(home, "plugin", "add", f"{plugin}@ai-tools")


def subject(name, variant, case, prior=None):
    task = json.loads(Path("cases.json").read_text())[case]
    trial = Path("trials", name).resolve()
    (trial / "tmp").mkdir(parents=True)
    shutil.copytree(Path("homes", variant), trial / "home", symlinks=True)
    shutil.copytree(Path("sources", task["source"]), trial / "work", symlinks=True)
    if prior:
        earlier = Path("trials", prior)
        file = next((earlier / "tmp").rglob("*.md"), None) or next(documents(earlier), earlier / "reply.md")
        target = trial / "work" / task["prior"]
        target.parent.mkdir(exist_ok=True)
        target.write_text(file.read_text().replace(str(earlier.resolve() / "work") + "/", ""))
        for command in (["add", "-A"], ["-c", "user.name=eval", "-c", "user.email=eval@example.invalid",
                                        "commit", "-qm", "Add document"]):
            subprocess.run(["git", *command], cwd=trial / "work", check=True)
    login = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")) / "auth.json"
    if json.loads(login.read_text()).get("auth_mode") != "chatgpt":
        sys.exit("Expected a ChatGPT login")
    (trial / "home/auth.json").symlink_to(login.resolve())
    names_only = bool(os.environ.get("NAMES_ONLY"))
    listing = [] if names_only else ["--disable", "omit_skill_descriptions"]
    start = time.monotonic()
    try:
        with (trial / "trace.jsonl").open("w") as out, (trial / "err.log").open("w") as err:
            codex(trial / "home", "exec", *listing, "--skip-git-repo-check", "-m", SUBJECT,
                  "--effort", "low", "--sandbox", "workspace-write",
                  # Parallel trials must not share /tmp. TMPDIR stays writable.
                  "-c", "sandbox_workspace_write.exclude_slash_tmp=true",
                  "--json", "-o", str(trial / "reply.md"), task["prompt"],
                  cwd=trial / "work", stdout=out, stderr=err, timeout=900)
    finally:
        (trial / "home/auth.json").unlink()
    (trial / "meta.json").write_text(json.dumps(
        {"variant": variant, "case": case, "model": SUBJECT, "effort": "low", "names_only": names_only,
         "seconds": round(time.monotonic() - start)}))


def judge(name, case, *names):
    task = json.loads(Path("cases.json").read_text())[case]
    folder = Path("judges", name).resolve()
    folder.mkdir(parents=True)
    shutil.copytree(Path("sources", task["source"]), folder / "work/source", symlinks=True)
    if len(names) > 3:
        sys.exit("Compare at most three answers")
    order = list(names)
    random.SystemRandom().shuffle(order)
    (folder / "key.json").write_text(json.dumps(order))
    for label, joined in zip("ABC", order):
        answer = folder / "work" / label
        answer.mkdir()
        for trial in joined.split("+"):
            collect(Path("trials", trial).resolve(), answer, None if "+" in joined else [case, *task.get("also", [])])
    start = time.monotonic()
    prompt = f"{task.get('question', QUESTION)}\n\nThe request was: {task['prompt']}\nReader: {task['reader']}"
    # Judges only read files, so give them what Git would show.
    prompt += f"\nEstablished with Git: {task['facts']}" if "facts" in task else ""
    result = subprocess.run(
        ["claude", "-p", prompt, "--model", JUDGE, "--effort", "medium", "--tools", "Read,Grep,Glob",
         "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence", "--output-format", "json"],
        cwd=folder / "work", stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=900, check=True)
    (folder / "result.json").write_text(result.stdout)
    (folder / "verdict.md").write_text(json.loads(result.stdout)["result"])
    (folder / "seconds").write_text(str(round(time.monotonic() - start)))


def documents(trial):
    """Markdown the trial wrote into its repository."""
    status = subprocess.check_output(["git", "status", "--porcelain", "-uall"], cwd=trial / "work", text=True)
    return (trial / "work" / line[3:] for line in status.splitlines() if line.endswith(".md"))


def collect(trial, answer, cases):
    """Copy the reply and every document it delivered, without paths that identify the trial."""
    found = json.loads((trial / "meta.json").read_text())["case"]
    if cases and found not in cases:
        sys.exit(f"{trial} is a different case")
    files = [*(trial / "tmp").rglob("*.md"), *documents(trial)]
    (answer / f"reply-{found}.md").write_text((trial / "reply.md").read_text().replace(str(trial), "<trial>"))
    for file in files:
        target = answer / file.name
        if target.exists():
            target = answer / f"{found}-{file.name}"
        target.write_text(file.read_text().replace(str(trial), "<trial>"))


if __name__ == "__main__":
    os.umask(0o077)
    {"install": install, "subject": subject, "judge": judge}[sys.argv[1]](*sys.argv[2:])
