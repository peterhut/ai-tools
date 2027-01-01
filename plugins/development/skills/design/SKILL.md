---
name: design
description: Work out the technical approach for a change with the developer, then agree how and where to execute it.
disable-model-invocation: true
---

# Design

Reach agreement with the developer on the engineering approach and on how to execute it. Requirements come from refinement or the request. If the design shows that they conflict or cannot be met, take that point back to whoever owns them and continue with the parts it does not affect. Agreement on a design does not authorize implementation, tracker writes or starting other sessions.

## Agree on the approach

Read the governing item, earlier decisions, glossary, ADRs, code and evidence about consumers before asking. For tracked work use Core's `work-item-context` when installed. Carry settled decisions forward.

When precedent settles the design, state the approach in a few sentences and ask for one confirmation. Otherwise use [grilling](../../references/core/grilling/SKILL.md) for the choices that remain open, in dependency order. For each, give the realistic alternatives, their consequences and your recommendation. Include what existing consumers would have to change, even if the requirements do not mention them.

Stop asking once the choices that shape the approach are settled. Decide the rest yourself or leave it to the implementer, such as validation, field names and error messages. When the developer accepts your recommendations in advance, apply them, say what you chose and move on to execution.

Use [codebase design](../../references/codebase-design/SKILL.md) for interfaces, Knowledge's `research` for unknown facts and Review's `architecture-review` for an independent assessment when they would help.

Use [domain modeling](../../references/analysis/domain-modeling/SKILL.md) as decisions are made. Record an agreed term or qualifying decision in that turn, within write authority, and mark any ADR it replaces as superseded. Keep proposals in the conversation. Reuse the work item or conversation for the design itself. Write a separate document only when a reader needs one.

## Agree on execution

Divide substantial work into slices that can each be reviewed and verified. Name real dependencies, an acceptance example for each slice and who verifies the integrated result. One session can carry several slices. When a check needs a particular machine, person or network, say which slice waits for it.

Recommend one next action, where to run it and why. Consider repository and network access, permissions, tools, checks and how much of this conversation the work needs. Say which capabilities you could not confirm.

- **One execution stream:** continue with `implement`, here or in one new session. Several slices in sequence are still one stream.
- **Separate executions that need active management:** hand the agreed boundaries to Core's `coordinate`, even within one issue. It arranges assignment, dependencies and progress. Each stream uses `implement`, and engineering assurance stays with it. The message for the coordinating session starts with `coordinate`, also when that person takes a stream themselves.

Give the exact command to use, such as `$development:implement issue 12` or `$core:coordinate issue 12` in Codex, or the same with `/` in Copilot. For a new session, use [handoff](../../references/core/handoff/SKILL.md) to write a message its recipient can act on without this conversation: what the developer agreed, what you chose yourself, which details the implementer may choose, constraints, dependencies, checks and open decisions, with links to records it can open. Include the text of anything it cannot reach, such as uncommitted ADRs. If you cannot dispatch or update the tracker, list the steps for the developer and what remains pending.

Finish when the developer agrees to the approach and the execution. Start implementing only if they ask.
