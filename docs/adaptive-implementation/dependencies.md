# Updating engineering workflow dependencies

The [dependency manifest](apm.yml) and [lockfile](apm.lock.yaml) pin the selected Matt Pocock skills to one revision. APM 0.39.2 resolves the skill subdirectories, carries the upstream MIT notices and packs the complete skill trees. Development places them under `references/upstream/`. Codex and Copilot register the workflow entrypoints as skills. [APM dependency documentation](https://microsoft.github.io/apm/consumer/manage-dependencies/)

To reproduce the current point-in-time build, run these commands from the repository root with APM 0.39.2 on PATH. The temporary workspace keeps APM's deployment paths out of the working tree.

```sh
retro_build=$(mktemp -d)
cp docs/adaptive-implementation/apm.yml docs/adaptive-implementation/apm.lock.yaml "$retro_build/"
(
  cd "$retro_build" &&
  apm install --target codex --frozen &&
  apm pack --format agent-plugin -o packed
)
diff -r "$retro_build/packed/engineering-workflow-dependencies-0.1.0/skills" \
  plugins/development/references/upstream
```

For a manual update, review the upstream changes and change the pins together. Repeat the build with `apm install --target codex --no-frozen` to regenerate the lock. Replace the tracked upstream reference trees with the packed trees and copy back the lockfile. Keep the upstream files and notices intact.

The canonical council and why-review instructions live in the Review plugin. Ship exact copies as references in Development so standalone command names stay the same and the coordinator can load its dependencies on either host without a second plugin installation. When changing a canonical skill, refresh its bundled copy before releasing the dependent workflow. Verify the copies from the repo root:

```sh
for skill in council why-review; do
  diff -r "plugins/review/skills/$skill" \
    "plugins/development/references/architecture/$skill" || exit 1
done
```

Analysis and Improvement ship only the upstream trees they use. Refresh those
copies from Development when updating pins. Keep the following references
identical so each plugin works when installed on its own.

```bash
for path in plugins/{analysis,improvement}/references/upstream/*; do
  diff -r "plugins/development/references/upstream/${path##*/}" "$path" || exit 1
done
diff -r plugins/review/skills/council plugins/analysis/references/architecture/council
diff plugins/{development/skills/adaptive-implementation,analysis/skills/adaptive-refinement}/references/planning-council.md
diff -r plugins/improvement/skills/lifecycle-retro plugins/development/references/lifecycle-retro
for file in handover.md publication.md; do
  diff "plugins/improvement/skills/lifecycle-retro/references/$file" "plugins/analysis/references/lifecycle-retro/$file" || exit 1
done
```

Check the [workflow scenarios](scenarios.md) and [standalone retro examples](../engineering-retro/examples.md) for behavioral changes. In particular, check scope alignment, publication boundaries, integrated review, and independence before exchanging rationale. Run the repository's version and plugin validators. Consumers install through their native marketplace.

Work item context is a separate shared skill in the Core plugin. Adaptive refinement and adaptive implementation discover it through the host's installed skills. If the Core skill is missing, disclose the gap and use the standalone workflow. Automatic installation and dependency management for this skill are deferred.
