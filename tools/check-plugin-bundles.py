"""Check standalone copies and, optionally, releases against a Git base revision."""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PLUGINS = ROOT / "plugins"


def bundles():
    for role in ("analysis", "development"):
        yield "review/skills/council", f"{role}/references/architecture/council"
        yield "core/skills/handoff", f"{role}/references/core/handoff"
        yield "core/references/grilling", f"{role}/references/core/grilling"
    yield "core/references/writing-for-agents", "analysis/references/core/writing-for-agents"
    yield "core/references/writing-for-agents", "development/references/core/writing-for-agents"
    yield "core/references/writing-for-agents", "improvement/references/core/writing-for-agents"
    yield "review/skills/why-review", "development/references/architecture/why-review"
    yield ("development/skills/adaptive-implementation/references/planning-council.md",
           "analysis/skills/adaptive-refinement/references/planning-council.md")
    yield "analysis/skills/domain-modeling", "development/references/analysis/domain-modeling"
    yield "development/references/codebase-design", "analysis/references/codebase-design"
    yield ("development/skills/codebase-design/SKILL.md",
           "development/explicit-skills/codebase-design/SKILL.md")
    yield "review/skills/code-review", "development/references/review/code-review"


def check_retro(role):
    source = PLUGINS / "improvement/skills/retro"
    target = PLUGINS / role / "references/retro"
    files = {"LICENSE", "references/session.md", "references/criteria.md", "references/publication.md"}
    if role == "development":
        files.add("references/delivery.md")
    actual = {path.relative_to(target).as_posix() for path in target.rglob("*") if path.is_file()}
    if actual != files:
        yield f"{role}: unexpected or missing retro files: {sorted(actual ^ files)}"
    for file in sorted(files & actual):
        if not (source / file).is_file() or (source / file).read_bytes() != (target / file).read_bytes():
            yield f"Refresh {target / file} from {source / file}"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def check_release(plugin, base):
    package = f"plugins/{plugin}"
    paths = [f"{package}/{part}" for part in ("skills", "explicit-skills", "references")]
    if not git("diff", "--name-only", base, "--", *paths):
        return
    manifest = f"{package}/plugin.json"
    codex = f"{package}/.codex-plugin/plugin.json"
    version = json.loads((ROOT / manifest).read_text())["version"]
    cached = json.loads((ROOT / codex).read_text())["version"]
    prefix, _, stamp = cached.partition("+codex.")
    if prefix != version or not re.fullmatch(r"[0-9]{14}", stamp):
        yield f"{plugin}: align both versions and refresh the Codex cachebuster"
    if git("ls-tree", base, "--", manifest):
        old = json.loads(git("show", f"{base}:{manifest}"))["version"]
        previous = json.loads(git("show", f"{base}:{codex}"))["version"]
        if tuple(map(int, version.split("."))) <= tuple(map(int, old.split("."))):
            yield f"{plugin}: bump the release above {old}"
        if stamp == previous.partition("+codex.")[2]:
            yield f"{plugin}: refresh the Codex cachebuster"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", help="Also check releases for tracked changes since this revision")
    args = parser.parse_args()
    errors = []
    for source, target in bundles():
        result = subprocess.run(["diff", "-qr", PLUGINS / source, PLUGINS / target])
        if result.returncode:
            errors.append(f"Refresh {target} from {source}")
    for role in ("analysis", "development"):
        errors.extend(check_retro(role))
    if args.base:
        for plugin in sorted(PLUGINS.iterdir()):
            if plugin.is_dir():
                errors.extend(check_release(plugin.name, args.base))
    if errors:
        sys.exit("\n".join(errors))
    print("Plugin bundle checks passed.")


if __name__ == "__main__":
    main()
