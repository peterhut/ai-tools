# Updating engineering workflow dependencies

The [dependency manifest](../../plugins/engineering-workflow/apm.yml) and [lockfile](../../plugins/engineering-workflow/apm.lock.yaml) pin the selected Matt Pocock skills to one revision. APM 0.39.2 resolves the skill subdirectories, carries the upstream MIT notices and packs the complete skill trees. The native package places them under `references/upstream/`. Codex and Copilot register the two explicit workflow entrypoints. [APM dependency documentation](https://microsoft.github.io/apm/consumer/manage-dependencies/)

To reproduce the current point-in-time build, run these commands from the repository root with APM 0.39.2 on PATH. The temporary workspace keeps APM's deployment paths out of the working tree.

```sh
retro_build=$(mktemp -d)
cp plugins/engineering-workflow/apm.yml plugins/engineering-workflow/apm.lock.yaml "$retro_build/"
(
  cd "$retro_build" &&
  apm install --target codex --frozen &&
  apm pack --format agent-plugin -o packed
)
diff -r "$retro_build/packed/engineering-workflow-dependencies-0.1.0/skills" \
  plugins/engineering-workflow/references/upstream
```

For a manual update, review the upstream changes and change the pins together. Repeat the build with `apm install --target codex --no-frozen` to regenerate the lock. Replace the tracked upstream reference trees with the packed trees and copy back the lockfile. Keep the upstream files and notices intact.

The canonical council and why-review instructions live in the architecture plugin. Ship exact copies as references in `engineering-workflow` so standalone command names stay the same and the coordinator can load its dependencies on either host without a second plugin installation. When changing a canonical skill, refresh its bundled copy before releasing the dependent workflow. Verify the copies from the repo root:

```sh
for skill in council why-review; do
  diff -r "plugins/architecture/skills/$skill" \
    "plugins/engineering-workflow/references/architecture/$skill" || exit 1
done
```

Check the [workflow scenarios](scenarios.md) and [standalone retro examples](../engineering-retro/examples.md) for behavioral changes. In particular, check scope alignment, publication boundaries, integrated review, and independence before exchanging rationale. Run the repository's version and plugin validators. Consumers install through their native marketplace.

Work item context is a separate shared skill in the Core plugin. Adaptive implementation discovers it through the host's installed skills; it is not copied into this package or added to the APM bundle. A missing Core skill is an accepted limitation: disclose it and preserve the standalone workflow. Automatic installation and dependency management for this skill are deferred.
