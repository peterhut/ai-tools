# Updating retrospective dependencies

The [dependency manifest](../../plugins/engineering-workflow/apm.yml) and [lockfile](../../plugins/engineering-workflow/apm.lock.yaml) pin Matt Pocock's retro and writing-for-agents to the same commit. APM 0.39.2 resolved the skill subdirectories, carried the upstream MIT license notices and packed both skill trees. The native marketplace package embeds the packed trees under `references/upstream/`, outside either host's configured skill directories. This keeps only the wrapper visible to users. [APM dependency documentation](https://microsoft.github.io/apm/consumer/manage-dependencies/)

To reproduce the current point-in-time build, run these commands from the repository root with APM 0.39.2 on PATH. The temporary workspace keeps APM's deployment paths out of the working tree.

```sh
retro_build=$(mktemp -d)
cp plugins/engineering-workflow/apm.yml plugins/engineering-workflow/apm.lock.yaml "$retro_build/"
(
  cd "$retro_build" &&
  apm install --target codex --frozen &&
  apm pack --format agent-plugin -o packed
)
diff -r "$retro_build/packed/engineering-retro-dependencies-0.1.0/skills" \
  plugins/engineering-workflow/references/upstream
```

For a manual update, change both commit pins in the manifest, then repeat the build with `apm install --target codex --no-frozen` to regenerate the lock. Review the upstream changes and license notices, replace the tracked reference trees with the packed skill trees, and copy back the generated lockfile. Recheck the wrapper's use of the upstream categories and links. Verify a standalone case, a feature case and an empty result, then follow the repository's version update and plugin validation instructions. Consumers install through their native marketplace.
