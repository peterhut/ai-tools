# Repository instructions

## Plugin versioning

When changing any plugin skill, viewer, verifier, or other behavior, make a minor or patch
release decision and update both plugin manifests before handing off the change:

- Set `plugins/<name>/plugin.json` and `plugins/<name>/.codex-plugin/plugin.json` to the same
  `MAJOR.MINOR.PATCH` version, with no suffix.
- Leave marketplace metadata versions unchanged unless the marketplace definition itself changed.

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
