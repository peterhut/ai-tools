# Updating engineering workflow dependencies

The [dependency manifest](apm.yml) and [lockfile](apm.lock.yaml) pin only Matt Pocock’s retro skill. APM 0.39.2 packs the unmodified tree with its MIT notice. [APM dependency documentation](https://microsoft.github.io/apm/consumer/manage-dependencies/)

To reproduce the current point-in-time build, run these commands from the repository root with APM 0.39.2 on PATH. The temporary workspace keeps APM's deployment paths out of the working tree.

```sh
retro_build=$(mktemp -d)
cp docs/adaptive-implementation/apm.yml docs/adaptive-implementation/apm.lock.yaml "$retro_build/"
(
  cd "$retro_build" &&
  apm install --target codex --frozen &&
  apm pack --format agent-plugin -o packed
)
skills="$retro_build/packed/engineering-workflow-dependencies-0.1.0/skills"
diff -r "$skills" \
  plugins/development/references/upstream
```

For a manual update, review the upstream changes and update the pin. Repeat the build with `apm install --target codex --no-frozen` to regenerate the lock. Review the packed tree before replacing both bundled copies. Copy back the lockfile and keep all upstream notices intact.

## Specification, slicing and execution

[Refinement](../../plugins/analysis/skills/adaptive-refinement/SKILL.md) and
[alignment](../../plugins/development/skills/adaptive-implementation/references/alignment.md)
synthesize requirements locally. Development maintains
[slicing](../../plugins/development/skills/adaptive-implementation/references/slicing.md)
and [execution](../../plugins/development/skills/adaptive-implementation/references/implementation.md)
in the workflow. These practices draw on Matt Pocock’s
[engineering skills at adadb05](https://github.com/mattpocock/skills/tree/adadb05629fd2a12717e1db6b4aa698116b6c3c9/skills/engineering)
(`to-spec`, `to-tickets`, `implement`, `implement-spec`). Keep the
[MIT notice](../../plugins/development/skills/adaptive-implementation/references/LICENSE)
with the adapted guidance. See the [migration checks](../../evals/adaptive-implementation/migration/README.md).

## Grilling

Core owns the [original grilling tree](../../plugins/core/references/grilling)
from [Matt Pocock’s skills at adadb05](https://github.com/mattpocock/skills/tree/adadb05629fd2a12717e1db6b4aa698116b6c3c9/skills/productivity/grilling).
It is maintained outside APM. Compare `SKILL.md` and `agents/openai.yaml`
byte for byte with that directory and `LICENSE` with the repository root at
the same revision. Keep host policy in the [Codex entrypoint](../../plugins/core/skills/grilling)
and the [Copilot entrypoint](../../plugins/core/explicit-skills/grilling).
Copilot searches the explicit directory first.

Analysis and Development bundle this tree at `references/core/grilling`.
Their workflows read it locally under their existing decision rules.
See the [invocation and workflow checks](../../evals/grilling/README.md).

## Writing for agents

Core owns the unchanged [writing-for-agents tree](../../plugins/core/references/writing-for-agents)
from [Matt Pocock’s skills at adadb05](https://github.com/mattpocock/skills/tree/adadb05629fd2a12717e1db6b4aa698116b6c3c9/skills/productivity/writing-for-agents).
Its `SKILL.md`, `SKILL-MECHANICS.md`, `agents/openai.yaml`, and MIT license
remain byte-for-byte copies. Host invocation settings live in the separate Core
entrypoint at [skills/writing-for-agents](../../plugins/core/skills/writing-for-agents).
Analysis, Development, and Improvement keep synchronized copies under
`references/core/writing-for-agents` for standalone use. The bundle check verifies
each copy. The APM manifest and lockfile no longer own this skill.

## Domain modeling

Analysis owns [domain-modeling](../../plugins/analysis/skills/domain-modeling),
adapted from [Matt Pocock’s MIT-licensed skill at adadb05](https://github.com/mattpocock/skills/tree/adadb05629fd2a12717e1db6b4aa698116b6c3c9/skills/engineering/domain-modeling).
Maintain the skill and both formats together outside APM. Preserve the upstream
description and license. Keep the [Copilot entrypoint](../../plugins/analysis/explicit-skills/domain-modeling/SKILL.md)
discoverable with the same description. Codex loads the canonical directory directly.

Refinement reads the Analysis skill. Sync its entire directory to
`plugins/development/references/analysis/domain-modeling` for standalone
implementation. Council can use the installed skill optionally. Its historical
source citations stay pinned. Preserve immediate authorized capture and
history-preserving supersession when reviewing upstream changes.
See the [comparison and replay instructions](../../evals/domain-modeling/README.md).

## Design, review and handoff

The following sources come from [Matt Pocock’s MIT-licensed skills at adadb05](https://github.com/mattpocock/skills/tree/adadb05629fd2a12717e1db6b4aa698116b6c3c9/skills).
Keep the repository-root MIT notice in each tree and in its standalone bundles.
These three skills are maintained outside APM.

- Development owns [codebase-design](../../plugins/development/references/codebase-design).
  Compare every file with `skills/engineering/codebase-design` at the pin,
  plus the upstream root license. Both host entrypoints retain the upstream
  description and allow discovery. Analysis carries the same tree under
  `references/codebase-design` for planning council. The [engineering glossary](../engineering/GLOSSARY.md)
  remains a repository reference for authors and reviewers. See the [design evaluation](../../evals/codebase-design/README.md).
- Review owns [code-review](../../plugins/review/skills/code-review), adapted
  from `skills/engineering/code-review`. Development reads its synchronized
  copy under `references/review/code-review` once for the integrated change.
  See the [review evaluation](../../evals/code-review/README.md).
- Core owns [handoff](../../plugins/core/skills/handoff), adapted from
  `skills/productivity/handoff`. Analysis and Development read local copies
  under `references/core/handoff`. See the [handoff evaluation](../../evals/handoff/README.md).

For review and handoff, keep Codex’s explicit-only policy in `agents/openai.yaml`
and Copilot’s in the first matching `explicit-skills` wrapper. Workflows read
the local references under their own authority. See the [workflow comparison](../../evals/adaptive-implementation/standalone/README.md).

## Keeping standalone copies in sync

[The bundle check](../../tools/check-plugin-bundles.py) lists each source and
its consumers. Review owns Council and Why Review. Improvement owns Lifecycle
Retro. Development owns Planning Council and the pinned retro tree. Core owns writing-for-agents and its standalone fallback copies.
Analysis carries only the handover and publication parts of Lifecycle Retro.

Run the same check as the pull request workflow from the repository root.
Use the target branch as the base for release checks.

```sh
python3 tools/check-plugin-bundles.py --base origin/main
```

Without `--base`, the command checks only file and directory equality. A missing,
extra or different file fails the check. Refresh each reported destination
from its source, including deletions. Bump both manifests for every changed
plugin, including consumers, refresh each Codex cachebuster and validate each
plugin as described in [AGENTS.md](../../AGENTS.md). Stage new files before
checking release versions against the base.

Prefer discovering optional shared skills through the host. Bundle only
guidance needed for standalone behavior. Discover Core’s coordination and work item context skills separately.

Check the [workflow scenarios](scenarios.md) and [standalone retro examples](../engineering-retro/examples.md) for behavioral changes. In particular, check scope alignment, publication boundaries, integrated review, and independence before exchanging rationale. Run the repository's version and plugin validators. Consumers install through their native marketplace.

Work item context is a separate shared skill in the Core plugin. Adaptive refinement and adaptive implementation discover it through the host's installed skills. If the Core skill is missing, disclose the gap and use the standalone workflow. Automatic installation and dependency management for this skill are deferred.
