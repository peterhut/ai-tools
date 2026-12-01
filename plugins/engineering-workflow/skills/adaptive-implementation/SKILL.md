---
name: adaptive-implementation
description: Coordinate an engineering change from alignment through implementation, integrated review, PR delivery, and retrospective.
---

# Adaptive implementation

Own the run in the current conversation. Scope and decision risk scale independently: a small change can need a council, and a wide mechanical change can need many slices with little design discussion.

Read linked skills as references for the named discipline. This workflow supplies their scope, invocation, sequencing, and authorization. Follow the actual host's tool and permission rules.

1. **Align.** Start with [alignment](references/alignment.md) even when the user supplies agreed requirements. Identify the aligned spec, accepted decisions, material unknowns, verification, and delivery scope. Carry forward prior agreements and resolve consequential open decisions before dependent implementation.
2. **Design when needed.** Use the aligned spec, glossary, ADRs, and code. Investigate facts and clarify missing user requirements. Use the [planning council](references/planning-council.md) when a consequential choice remains open and independent alternatives could change the decision. Reopen accepted decisions only when their premises change. Record settled domain language and eligible accepted ADRs.
3. **Plan and implement.** Use [implementation](references/implementation.md) to choose one implementation stream or verifiable slices. Settle shared work before dispatching dependent slices. Keep local verification focused and integrate each change against the agreed scope. Bring shared contract changes and other consequential deviations to the user before affected work proceeds.
4. **Review and deliver.** Use [integrated review and delivery](references/review-and-delivery.md) to verify and review the combined change against the aligned spec and repository standards. Investigate rationale and trade-offs where warranted. Resolve material findings and reverify changes before handing off the agreed delivery, normally a PR.
5. **Retrospect once.** After integrated review and the agreed delivery are complete, follow the bundled [lifecycle retro](../lifecycle-retro/SKILL.md) with the completed feature as its scope. Give it references to the aligned spec, decisions and rejected alternatives, slice implementation reports, review findings, checks, the final delivery, and available human feedback. Include the retro outcome and its brief optional feedback invitation in the readout. Applying a lesson or filing an issue requires a specific request.

Keep the user in the main conversation. Prefer references to existing records. When another coordinator needs to resume, save a compact [handoff](../../references/upstream/handoff/SKILL.md) with the aligned spec, accepted decisions, current revision, verification, open questions, and next work. Choose a local location accessible to the intended recipient. A phase transition in the same context does not require a handoff.
