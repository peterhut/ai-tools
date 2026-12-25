---
name: adaptive-implementation
description: Coordinate an engineering change from alignment through implementation, integrated review, PR delivery, and retrospective.
---

# Adaptive implementation

Own the run in the current conversation. Scope and decision risk scale independently: a small change can need a council, and a wide mechanical change can need many slices with little design discussion.

Read linked skills as references for the named discipline. This workflow supplies their scope, invocation, sequencing, and authorization. Follow the actual host's tool and permission rules.

When the task is tied to a work item, discover and load the installed `work-item-context` skill (from Core) using the host's skill mechanism. Use it at alignment, before consequential actions, for reviewer briefs, and for meaningful checkpoints and fresh-session handoffs. It is a shared skill, not bundled here; if unavailable, disclose that limitation and continue the standalone workflow under existing authorization. Do not copy or automatically install the missing skill. With no governing item, use the standalone path below.

1. **Align.** Start with [alignment](references/alignment.md) even when the user supplies agreed requirements. Identify the aligned spec, accepted decisions, material unknowns, verification, and delivery scope. Carry forward prior agreements and resolve consequential open decisions before dependent implementation.
2. **Design when needed.** Use the aligned spec, glossary, ADRs, and code. Investigate facts and clarify missing user requirements. Use the [planning council](references/planning-council.md) when a consequential choice remains open and independent alternatives could change the decision. Reopen accepted decisions only when their premises change. Record settled domain language and eligible accepted ADRs.
3. **Plan and implement.** Use [implementation](references/implementation.md) to choose one implementation stream or verifiable slices. Settle shared work before dispatching dependent slices. Keep local verification focused and integrate each change against the agreed scope. Bring shared contract changes and other consequential deviations to the user before affected work proceeds.
   Keep obvious mistakes and simple compiler errors inline. For an unexplained failure, a fix that leaves the problem unresolved, competing explanations worth testing, or symptoms crossing component or environment boundaries, use [investigation during delivery](references/implementation.md#investigation-during-delivery) before trying another fix.
4. **Review and deliver.** Use [integrated review and delivery](references/review-and-delivery.md) to verify and review the combined change against the aligned spec and repository standards. Investigate rationale and trade-offs where warranted. Resolve material findings and reverify changes before handing off the agreed delivery, normally a PR.
5. **Retrospect once.** After integrated review and the agreed delivery are complete, follow the bundled [lifecycle retro](../../references/lifecycle-retro/SKILL.md) with the completed feature as its scope. Give it references to the aligned spec, decisions and rejected alternatives, slice implementation reports, review findings, checks, the final delivery, and available human feedback. Include the retro outcome and its brief optional feedback invitation in the readout. Applying a lesson or filing an issue requires a specific request.

Before a meaningful transfer of responsibility (such as independent review or operational ownership) or loss of context during the run, use [lifecycle retro's handover mode](../../references/lifecycle-retro/references/handover.md). Use the same evidence in the final feature retrospective when relevant.

Keep the user in the main conversation. Prefer references to existing records. When another coordinator needs to resume, use the bundled [handoff](../../references/core/handoff/SKILL.md) with the aligned spec, accepted decisions, current revision, verification, open questions, and next work. Respect the requested destination. For a tracker checkpoint use Core’s work-item-context within scoped write authority. If unavailable, give the recipient a copyable response or an authorized accessible file and identify what the tracker lacks. A phase transition in the same context does not require a handoff.
