"""Check plugin manifests, skills, marketplaces and standalone copies.

With --base, also check that changed plugins have a new release version.
"""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]
PLUGINS = ROOT / "plugins"
FRONT_MATTER_KEYS = {"name", "description", "license", "allowed-tools", "metadata",
                     "disable-model-invocation"}


def bundles():
    for role in ("analysis", "development"):
        yield "core/skills/handoff", f"{role}/references/core/handoff"
        yield "core/references/grilling", f"{role}/references/core/grilling"
    yield "core/references/writing-for-agents", "analysis/references/core/writing-for-agents"
    yield "core/references/writing-for-agents", "development/references/core/writing-for-agents"
    yield "core/references/writing-for-agents", "improvement/references/core/writing-for-agents"
    yield "analysis/skills/domain-modeling", "development/references/analysis/domain-modeling"
    yield "development/references/codebase-design", "analysis/references/codebase-design"
    yield ("development/skills/codebase-design/SKILL.md",
           "development/explicit-skills/codebase-design/SKILL.md")
    yield "review/skills/code-review", "development/references/review/code-review"
    for file in ("dimensions.md", "discovery.md"):
        yield (f"visualisation/skills/architecture-views/references/{file}",
               f"knowledge/references/visualisation/architecture-views/{file}")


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


def text(value):
    return isinstance(value, str) and bool(value.strip())


def mapping(value):
    return value if isinstance(value, dict) else {}


def read_json(path, errors):
    try:
        return mapping(json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        errors.append(f"{path.relative_to(ROOT)}: {error}")
        return {}


def check_manifests(plugin):
    errors = []
    copilot = read_json(plugin / "plugin.json", errors)
    codex = read_json(plugin / ".codex-plugin/plugin.json", errors)
    if errors:
        return errors
    for label, manifest in (("plugin.json", copilot), (".codex-plugin/plugin.json", codex)):
        where = f"{plugin.name}/{label}"
        if manifest.get("name") != plugin.name:
            errors.append(f"{where}: name must be {plugin.name}")
        if not text(manifest.get("description")):
            errors.append(f"{where}: description is required")
        if not re.fullmatch(r"(0|[1-9]\d*)(\.(0|[1-9]\d*)){2}", str(manifest.get("version"))):
            errors.append(f"{where}: version must be MAJOR.MINOR.PATCH, with no suffix")
    if copilot.get("version") != codex.get("version"):
        errors.append(f"{plugin.name}: the two manifests have different versions")

    # Codex must not see explicit-skills. Copilot searches it first, and may then skip
    # skills/ only when every skill there has an explicit-skills entrypoint.
    declared = copilot.get("skills")
    declared = declared if isinstance(declared, list) else [declared]
    skills, explicit = plugin / "skills", plugin / "explicit-skills"
    allowed = [["skills/"]]
    if explicit.is_dir():
        allowed = [["explicit-skills/", "skills/"]]
        if {path.name for path in skills.iterdir()} <= {path.name for path in explicit.iterdir()}:
            allowed.append(["explicit-skills/"])
    if declared not in allowed:
        errors.append(f"{plugin.name}/plugin.json: skills must be one of {allowed}")
    if codex.get("skills") != "./skills/":
        errors.append(f"{plugin.name}/.codex-plugin/plugin.json: skills must be ./skills/")

    interface = mapping(codex.get("interface"))
    for field in ("displayName", "shortDescription", "longDescription", "developerName", "category"):
        if not text(interface.get(field)):
            errors.append(f"{plugin.name}: Codex interface.{field} is required")
    # Codex ignores prompts beyond these limits.
    prompts = interface.get("defaultPrompt")
    if not (isinstance(prompts, list) and 1 <= len(prompts) <= 3
            and all(text(prompt) and len(prompt) <= 512 for prompt in prompts)):
        errors.append(f"{plugin.name}: Codex interface.defaultPrompt must be 1-3 prompts "
                      "of at most 512 characters")
    return errors


def read_yaml(source, where, errors):
    try:
        return mapping(yaml.safe_load(source))
    except yaml.YAMLError as error:
        errors.append(f"{where}: invalid YAML: {error}")
        return {}


def check_skill(path):
    errors = []
    where = path.relative_to(ROOT)
    match = re.match(r"---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.DOTALL)
    if not match:
        return [f"{where}: missing front matter"]
    meta = read_yaml(match[1], where, errors)
    if errors:
        return errors
    name, description = meta.get("name"), meta.get("description")
    if name != path.parent.name or len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        errors.append(f"{where}: name must match its folder, in hyphen-case of at most 64 characters")
    if not text(description) or len(description) > 1024 or set("<>") & set(description):
        errors.append(f"{where}: description must be 1-1024 characters without < or >")
    if unknown := set(meta) - FRONT_MATTER_KEYS:
        errors.append(f"{where}: unknown front matter keys {sorted(map(str, unknown))}")
    if "disable-model-invocation" in meta and "explicit-skills" not in path.parts:
        errors.append(f"{where}: disable-model-invocation belongs only in explicit-skills")

    agent = path.parent / "agents/openai.yaml"
    if agent.is_file():
        where = agent.relative_to(ROOT)
        config = read_yaml(agent.read_text(encoding="utf-8"), where, errors)
        interface = mapping(config.get("interface"))
        if not all(text(interface.get(key)) for key in ("display_name", "short_description")):
            errors.append(f"{where}: interface needs display_name and short_description")
        allow = mapping(config.get("policy")).get("allow_implicit_invocation", True)
        if not isinstance(allow, bool):
            errors.append(f"{where}: policy.allow_implicit_invocation must be true or false")
    return errors


def check_marketplaces(names):
    errors = []
    for file, source in ((".agents/plugins/marketplace.json",
                          lambda name: {"source": "local", "path": f"./plugins/{name}"}),
                         (".github/plugin/marketplace.json", lambda name: f"plugins/{name}")):
        entries = read_json(ROOT / file, errors).get("plugins", [])
        listed = {entry.get("name"): entry.get("source") for entry in entries}
        if len(listed) != len(entries) or listed != {name: source(name) for name in names}:
            errors.append(f"{file}: must list each folder in plugins/ once, with its path")
    return errors


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def check_release(plugin, base):
    package = f"plugins/{plugin}"
    paths = [f"{package}/{part}" for part in ("skills", "explicit-skills", "references")]
    if not git("diff", "--name-only", base, "--", *paths):
        return
    manifest = f"{package}/plugin.json"
    version = json.loads((ROOT / manifest).read_text())["version"]
    if git("ls-tree", base, "--", manifest):
        old = json.loads(git("show", f"{base}:{manifest}"))["version"]
        if tuple(map(int, version.split("."))) <= tuple(map(int, old.split("."))):
            yield f"{plugin}: bump the release above {old}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", help="Also check releases for tracked changes since this revision")
    args = parser.parse_args()
    plugins = sorted(path for path in PLUGINS.iterdir() if path.is_dir())
    errors = check_marketplaces([plugin.name for plugin in plugins])
    for plugin in plugins:
        errors.extend(check_manifests(plugin))
    for skill in sorted(PLUGINS.rglob("SKILL.md")):
        errors.extend(check_skill(skill))
    invalid = bool(errors)
    for source, target in bundles():
        result = subprocess.run(["diff", "-qr", PLUGINS / source, PLUGINS / target])
        if result.returncode:
            errors.append(f"Refresh {target} from {source}")
    for role in ("analysis", "development"):
        errors.extend(check_retro(role))
    # Release comparison reads versions, so it needs valid manifests.
    if args.base and not invalid:
        for plugin in plugins:
            errors.extend(check_release(plugin.name, args.base))
    if errors:
        sys.exit("\n".join(errors))
    print("Plugin checks passed.")


if __name__ == "__main__":
    main()
