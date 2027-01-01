---
name: implement
description: Coordinate an engineering change from alignment through implementation, integrated review, PR delivery, and retrospective.
disable-model-invocation: true
---

# Implementation

Own the agreed engineering outcome in this conversation. Choose the technical approach and sequence within your mandate, also when running unattended. Read and respect the glossary, ADRs and earlier agreements that apply, along with governing scope and explicit user direction. Respect host rules and authority for delegation, publication and tracker writes.

Before editing, look for consequential choices the agreement leaves open. A choice is consequential when it breaks something others already rely on, leaves them with migration work, goes against an ADR, or materially changes domain meaning, acceptance, scope, cost or risk. New behaviour can do that before anyone uses it: a rule that the agreement leaves open, even for some cases only, is consequential when two sensible readings give people different results, such as which sales earn a commission. Agreement to change a public name or format does not settle what happens to its existing consumers.

Work can also disprove the reason a decision was made, for example when a consumer turns up that the owner did not know about. That decision is then open again, even if it was approved.

Routine details within the agreed outcome are yours, such as input format and how to handle invalid, missing or inconsistent input. Choose them and continue.

Ask the owner about a consequential choice before the edits that depend on it, unless the agreement settles it or delegates it to you. Being free to choose the design does not cover going against an ADR. Give the specific question, evidence, consequences and your recommendation, and group related questions. When the answer needs a conversation, recommend `design` for the technical approach or Analysis's `refine` for requirements, with the command and the question to start from. Work already within scope needs no such session. If nobody can answer, finish the independent work, leave the affected behaviour unchanged and report the question, what waits for it and the next action. Silence is not approval.

While you work, note the design and taste choices you make that the request, the records and existing conventions did not dictate, with the alternatives you weigh at the time. Keep one only if choosing differently would matter to what people see or do, reliability, security, cost or future change. Report the ones you kept, a handful at most and by consequence, in your final report and the PR. For each give the choice and its location, the credible alternative, why you chose it and what would change your mind. Never invent an alternative to fill the list. When nothing qualifies, leave it out. Carry the kept choices into a handoff, and apply the same filter to what delegated workers return.

Leave the glossary and ADRs unchanged and do not draft entries for them, unless the request asks for that edit. Approval to go against an ADR is not such a request. When you are asked to replace an ADR, keep its text, mark it superseded and link to the new one. When the result no longer matches a record, name the record and who approved the difference in your report and PR, and point to `design` for updating it. That does not block delivery.

Find the checks that apply in repository instructions, contributing guidance and CI, including those the default test command skips, and run the ones relevant to the integrated change. Where they would pass despite a plausible failure that matters, add a focused check within scope, such as a regression test. Report a blocked check or a remaining gap with whatever evidence stands in for it. Propose substantial reusable infrastructure separately.

Success requires evidence on the actual integrated revision, including independent specification and standards review. Identify who did what, findings, resolution, limitations and remaining work. Keep readiness pending required assurance. Deliver within scope, normally one PR after integration unless remote verification or requested feedback requires an early draft. Use Core's `pr-context` when installed before writing or updating the PR, so a developer can judge the whole branch there: what changes and why, how consumers outside the diff are affected, how to reverse it and which evidence belongs to which commit. Without it, cover the same points directly. A routine change needs only a few lines. Leave a fresh owner able to continue safely and capture useful learning at transfer or completion.

Use whatever helps. Research open questions. Diagnose observed discrepancies from evidence before fixing. For reproducible defects, observe the failure before correcting it and verify the correction against the original symptom. Optional Core work-item-context, explain and coordinate, Review architecture-review for a consequential design, Analysis investigate, codebase-design, [testing](references/testing.md), [review](../../references/review/code-review/SKILL.md), [handoff](../../references/core/handoff/SKILL.md), [session](../../references/retro/references/session.md) and [delivery](../../references/retro/references/delivery.md) are available as applicable. Disclose material capability gaps and proceed safely where possible.
