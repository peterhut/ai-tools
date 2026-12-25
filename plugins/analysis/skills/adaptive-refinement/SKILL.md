---
name: adaptive-refinement
description: Refine a proposed change, clarify product or architecture decisions, or resume refinement across roles and prepare a developer design handoff.
---

# Adaptive refinement

Help the responsible humans clarify conflicts and reduce risk enough for the next step. Start from the requested contribution and scale inquiry to uncertainty and consequence. Refinement ends with an agreed next step or an actionable account of what prevents it.

## Establish context

For a governing work item, discover and load the installed Core `work-item-context` skill through the host's skill mechanism. Use it to load governing scope and decisions, refresh evidence before consequential actions, and checkpoint under scoped write authorization. Treat background items as evidence. If Core is unavailable, disclose the gap and use accessible evidence in standalone mode. A request without a governing item can start directly from the conversation and relevant artifacts.

Read current evidence and prior agreements before asking. Distinguish observed facts, accepted choices, proposals, conflicts, and missing evidence. Carry forward agreements whose premises still apply. Read [discovery and decisions](references/discovery-and-decisions.md) when the need, decision authority, or a consequential choice is unclear.

When asked to refine a candidate lesson that proposes changing a skill, use [skill improvement](references/skill-improvement.md) to scope the behavior change and its validation.

## Refine the requested part

Establish the problem, affected people, desired outcome, and relevant existing capabilities. Challenge the proposed intervention where uncertainty or consequence warrants it. A brief check is enough for routine work with clear evidence.

Use the roles that matter to the decisions at hand. The product owner leads purpose, scope, and priority. The architect leads system boundaries and consequential architecture constraints. A business analyst or subject matter expert leads domain semantics. A tester contributes acceptance scenarios, and a developer contributes feasibility. People can cover several roles. A product owner or architect can start or resume independently.

Investigate facts first. Use [grilling](../../references/core/grilling/SKILL.md) for material questions in dependency order, scoped to this contribution. Give evidence, consequences, and a recommendation, then seek a decision from the responsible human. Carry disagreements forward with both positions, their impact, and the next person or action. Continue unaffected work while the affected decision is open. An agent's recommendation, a tracker assignment, or a status does not establish human agreement.

When several consequential choices depend on one another, briefly scan for prerequisites and parallel work before going deep. When a material question is open, use [refinement decisions and evidence](references/discovery-and-decisions.md#choose-the-next-decision-or-investigation) to choose the next investigation, prototype, or human discussion. For investigations with separate owners or cross-item dependencies, use Core's `coordinate` when available to arrange evidence collection and return findings to the decision owner. Keep decision sequencing and council independence here. Without it, handle investigations locally in dependency order. Use Core's refinement task guidance if a specific piece of preparation needs separate tracking.

Use [domain-modeling](../domain-modeling/SKILL.md) to clarify ambiguous terms or record decisions. During refinement, capture agreed [language](../domain-modeling/GLOSSARY-FORMAT.md) and qualifying [architecture decisions](../domain-modeling/ADR-FORMAT.md) immediately within write scope, including constraints settled by the architect.

Synthesize the agreement in proportion to the change. Reuse an adequate work item, conversation or document. Capture the outcome, observable behaviour, scope, exclusions, constraints and acceptance examples, including consequential failure paths and how to verify them. No template, separate specification, triage or publication is required. When a proposed check would enforce a different obligation from the requirement, ask which governs or carry the question forward explicitly. Leave internal design choices with the developer unless a mechanism is an agreed constraint.

## Hand off the next step

Read [handoffs](references/handoffs.md) when passing work to another session, when working context may be lost, or when the outcome changes the item's next step. A focused role contribution may end with a decision, an unresolved question, or a continuation handoff. A change that needs no engineering design can go to the responsible process or capability owner. A developer design handoff carries agreed requirements and identifies residual risks and choices, including choices that still block implementation.

Use Core's readiness criteria before describing tracked work as ready for implementation. Report readiness separately from the next useful activity and from write authorization. Finish refinement with the agreed context and next action. Continue into implementation only under the user's authorization.
