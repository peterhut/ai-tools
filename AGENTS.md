# Repository instructions

## Plugin versioning

When changing any plugin skill, viewer, verifier, or other behavior, make a minor or patch
release decision and update both plugin manifests before handing off the change:

- Set `plugins/<name>/plugin.json` and `plugins/<name>/.codex-plugin/plugin.json` to the same
  `MAJOR.MINOR.PATCH` version, with no suffix.
- Leave marketplace metadata versions unchanged unless the marketplace definition itself changed.

## Skill evaluations

Before changing how a skill behaves, including a revision from PR feedback, read
[evaluate-skill](plugins/improvement/skills/evaluate-skill/SKILL.md) and apply it. Read it again in a
resumed or compacted session.

For evaluation runs use the latest Luna, Haiku, Terra or Sonnet the tool offers. Choose the model
under test for the intended deployment or sensitivity question; a cheap one that misses failures can
still be a useful subject. Choose the judge for the judgment required: Terra or Sonnet where it matters.
Record the exact model and effort of both and keep them fixed within a matched comparison.

## Markdown and linting

Don't hard-wrap prose in new or edited Markdown. Write each paragraph or list item on one line. If one gets too long, split it by idea or make it a list. Leave the wrapping of text you aren't otherwise changing.

`.github/workflows/lint.yml` checks Markdown, Python, shell scripts and workflows. After changing Markdown, run `npx --yes markdownlint-cli2@0.25.0`.

## Plugin checks

After changing anything under `plugins/` or a marketplace file, commit and run:

```sh
python3 tools/check-plugins.py --base origin/main
```

It checks manifests, skills, marketplaces, bundled copies and release versions, and needs PyYAML.
Omit `--base` to check uncommitted work without the release comparison.

The repository needs no other validator or version helper. Do not look for Codex's
`validate_plugin.py`, `update_plugin_cachebuster.py` or `quick_validate.py`, and never search
from `/` or across mounted disks: this can stall the machine. If the check cannot run, say so
in the handoff.
