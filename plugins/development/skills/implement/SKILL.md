---
name: implement
description: Coordinate an engineering change from alignment through implementation, integrated review, PR delivery, and retrospective.
---

# Implementation

Own the agreed engineering outcome in this conversation. Choose the approach and sequence. Preserve governing scope, decisions, durable knowledge and explicit user direction. Decide reversible details. Escalate consequential deviations before affected work. Respect host rules and authority for delegation, publication and tracker writes.

Success requires evidence on the actual integrated revision, including non-default checks and independent specification and standards review. Identify who did what, findings, resolution, limitations and remaining work. Keep readiness pending required assurance. Deliver within scope, normally one PR after integration unless remote verification or requested feedback requires an early draft. Use Core's `pr-context` when installed before writing or updating the PR, so a developer can judge the whole branch there: what changes and why, how consumers outside the diff are affected, how to reverse it and which evidence belongs to which commit. Without it, cover the same points directly. A routine change needs only a few lines. Leave a fresh owner able to continue safely and capture useful learning at transfer or completion.

Use whatever helps. Research open questions. Diagnose observed discrepancies from evidence before fixing. For reproducible defects, observe the failure before correcting it and verify the correction against the original symptom. Optional Core work-item-context, explain and coordinate, Review architecture-review for a consequential design, Analysis investigate, codebase-design, [testing](references/testing.md), [review](../../references/review/code-review/SKILL.md), [handoff](../../references/core/handoff/SKILL.md), [session](../../references/retro/references/session.md) and [delivery](../../references/retro/references/delivery.md) are available as applicable. Disclose material capability gaps and proceed safely where possible.
