# Maintaining engineering guidance

The twelve [original dependencies](https://github.com/peterhut/ai-tools/blob/3239d6e9d187be760bf0524f188f649b2573562a/docs/adaptive-implementation/apm.yml)
are maintained locally under [#71](https://github.com/peterhut/ai-tools/issues/71).
Review upstream ideas deliberately against the linked evaluations. Installed
workflows use local files. The source links below document provenance.

| Original | Disposition and owner | Consumers | Migration evidence |
| --- | --- | --- | --- |
| tdd | Replaced by Development’s [testing guidance](../../plugins/development/skills/implement/references/testing.md) | Implementation and verification | [#72](../../evals/adaptive-implementation/testing/README.md) |
| grilling | Adopted unchanged in Core, explicit | Direct users, refinement and design | [#74](../../evals/grilling/README.md) |
| writing-for-agents | Adopted unchanged in Core, discoverable | Direct users, refinement, implementation and retrospectives | [#76](../../evals/writing-for-agents/README.md) |
| domain-modeling | Adapted in Analysis | Direct users, refinement, design and optionally council | [#78](../../evals/domain-modeling/README.md) |
| codebase-design | Adopted unchanged in Development | Direct users, planning councils, design and implementation | [#80](../../evals/codebase-design/README.md) |
| code-review | Adapted in Review | Direct users and integrated review | [#80](../../evals/code-review/README.md) |
| handoff | Adapted in Core | Direct users, refinement and implementation | [#80](../../evals/handoff/README.md) |
| to-spec | Integrated in Analysis refinement | Refinement and Development alignment with the agreed specification | [#82][workflow] |
| to-tickets | Slicing adapted in Development’s design, otherwise left to the coordinator | Design and implementation planning | [#82][workflow], [#100](../../evals/design/README.md) |
| implement | Adapted in Development’s outcome guidance | Implementation and verification | [#82][workflow] |
| implement-spec | Adapted in Development’s delivery obligations | Coordinator from alignment through review and PR | [#82][workflow] |
| retro | Integrated in Improvement retro | Direct users, Development and Analysis handovers | [#85 and #65](../../evals/lifecycle-retro/README.md) |

[workflow]: ../../evals/adaptive-implementation/migration/README.md

## Retrospectives

[Retro](../../plugins/improvement/skills/retro/SKILL.md)
adapts investigation prompts from [Matt Pocock’s retro at adadb05](https://github.com/mattpocock/skills/blob/adadb05629fd2a12717e1db6b4aa698116b6c3c9/skills/engineering/retro/SKILL.md).
Keep the [MIT notice](../../plugins/improvement/skills/retro/LICENSE)
with each copy of the shared criteria. See [ADR 0009](../adr/0009-own-retrospective-guidance.md).

## Specification, slicing and execution

[Refinement](../../plugins/analysis/skills/refine/SKILL.md) synthesizes requirements.
[Implementation](../../plugins/development/skills/implement/SKILL.md) preserves
those decisions and chooses how to plan, divide and verify work. A developer who
wants to agree on the approach first uses [design](../../plugins/development/skills/design/SKILL.md),
which composes grilling and domain modeling as upstream `grill-with-docs` does.
Implementation uses neither. It leaves the glossary and ADRs unchanged unless asked, and
code review points out terms and decisions that may need a record. The
[former phase guides](https://github.com/peterhut/ai-tools/tree/91d3deb/plugins/development/skills/implement/references)
were retired in [#83](https://github.com/peterhut/ai-tools/issues/83).
The original practices draw on Matt Pocock’s
[engineering skills at adadb05](https://github.com/mattpocock/skills/tree/adadb05629fd2a12717e1db6b4aa698116b6c3c9/skills/engineering)
(`to-spec`, `to-tickets`, `implement`, `implement-spec`). Keep the
[MIT notice](../../plugins/development/skills/implement/references/LICENSE)
with the adapted guidance. See the [migration checks](../../evals/adaptive-implementation/migration/README.md).

## Grilling

Core owns the [original grilling tree](../../plugins/core/references/grilling)
from [Matt Pocock’s skills at adadb05](https://github.com/mattpocock/skills/tree/adadb05629fd2a12717e1db6b4aa698116b6c3c9/skills/productivity/grilling).
Compare `SKILL.md` and `agents/openai.yaml`
byte for byte with that directory and `LICENSE` with the repository root at
the same revision. Keep host policy in the canonical [skill](../../plugins/core/skills/grilling):
`agents/openai.yaml` blocks implicit use in Codex, and `disable-model-invocation: true`
does so in Claude Code and Copilot. The [explicit-skills wrapper](../../plugins/core/explicit-skills/grilling)
serves Copilot-specific evaluations.

Analysis and Development bundle this tree at `references/core/grilling`.
Refinement and design use it for unresolved choices.
See the [invocation and workflow checks](../../evals/grilling/README.md).

## Writing for agents

Core owns the unchanged [writing-for-agents tree](../../plugins/core/references/writing-for-agents)
from [Matt Pocock’s skills at adadb05](https://github.com/mattpocock/skills/tree/adadb05629fd2a12717e1db6b4aa698116b6c3c9/skills/productivity/writing-for-agents).
Its `SKILL.md`, `SKILL-MECHANICS.md`, `agents/openai.yaml`, and MIT license
remain byte-for-byte copies. Host invocation settings live in the separate Core
entrypoint at [skills/writing-for-agents](../../plugins/core/skills/writing-for-agents).
Analysis, Development, and Improvement keep synchronized copies under
`references/core/writing-for-agents` for standalone use. The bundle check verifies
each copy.

## Domain modeling

Analysis owns [domain-modeling](../../plugins/analysis/skills/domain-modeling),
adapted from [Matt Pocock’s MIT-licensed skill at adadb05](https://github.com/mattpocock/skills/tree/adadb05629fd2a12717e1db6b4aa698116b6c3c9/skills/engineering/domain-modeling).
Maintain the skill and both formats together. Preserve the upstream
description and license. Keep the [explicit-skills wrapper](../../plugins/analysis/explicit-skills/domain-modeling/SKILL.md)
with the same description for Copilot-specific evaluations. Codex and Copilot load the canonical directory.

Refinement reads the Analysis skill. Sync its entire directory to
`plugins/development/references/analysis/domain-modeling` for standalone
design. Council can use the installed skill optionally. Its historical
source citations stay pinned. Preserve immediate authorized capture and
history-preserving supersession when reviewing upstream changes.
See the [comparison and replay instructions](../../evals/domain-modeling/README.md).

## Design, review and handoff

The following sources come from [Matt Pocock’s MIT-licensed skills at adadb05](https://github.com/mattpocock/skills/tree/adadb05629fd2a12717e1db6b4aa698116b6c3c9/skills).
Keep the repository-root MIT notice in each tree and in its standalone bundles.

- Development owns [codebase-design](../../plugins/development/references/codebase-design).
  Compare every file with `skills/engineering/codebase-design` at the pin,
  plus the upstream root license. Both host entrypoints retain the upstream
  description and allow discovery. Analysis carries the same tree under
  `references/codebase-design` for planning council. The [engineering glossary](../engineering/GLOSSARY.md)
  remains a repository reference for authors and reviewers. See the [design evaluation](../../evals/codebase-design/README.md).
- Review owns [code-review](../../plugins/review/skills/code-review), adapted
  from `skills/engineering/code-review`. Development offers its synchronized
  copy under `references/review/code-review` for independent review.
  See the [review evaluation](../../evals/code-review/README.md).
- Core owns [handoff](../../plugins/core/skills/handoff), adapted from
  `skills/productivity/handoff`. Analysis and Development offer local copies
  under `references/core/handoff`. See the [handoff evaluation](../../evals/handoff/README.md).

For review and handoff, keep explicit-only policy in the canonical skill:
`agents/openai.yaml` for Codex and `disable-model-invocation: true` for Claude Code
and Copilot. Workflows read
the local references under their own authority. See the [workflow comparison](../../evals/adaptive-implementation/standalone/README.md).

## Keeping standalone copies in sync

[The plugin check](../../tools/check-plugins.py) lists each source and
its consumers. Core owns Council. Analysis keeps only its planning council guide and uses Core's skill when installed. Review owns Architecture Review and Review. Improvement owns Retro. Core owns writing-for-agents and its standalone fallback copies.
Analysis and Development carry session, shared criteria and publication.
Development also carries delivery. Only Improvement ships factory and the router.

Run the same check as the pull request workflow from the repository root.
Use the target branch as the base for release checks.

```sh
python3 tools/check-plugins.py --base origin/main
```

Without `--base`, the command skips the release comparison. A missing,
extra or different file fails the check. Refresh each reported destination
from its source, including deletions. Bump both manifests for every changed
plugin, including consumers, as described in [AGENTS.md](../../AGENTS.md). Stage new files before
checking release versions against the base.

Prefer discovering optional shared skills through the host. Bundle only
guidance needed for standalone behavior. Discover Core’s coordination, work item context, PR context and explain skills separately.
Council is explicit-only, so a host may not list it. The planning guide then asks the
owner to invoke it.

Check the [workflow scenarios](scenarios.md) and [standalone retro examples](../engineering-retro/examples.md) for behavioral changes. In particular, check scope alignment, publication boundaries, integrated review, and independence before exchanging rationale. Run the repository's version and plugin validators. Consumers install through their native marketplace.

Work item context is a separate shared skill in the Core plugin. Refinement and implementation can discover it through the host's installed skills. If the Core skill is missing, disclose the gap and use the standalone workflow. Automatic installation and dependency management for this skill are deferred.
