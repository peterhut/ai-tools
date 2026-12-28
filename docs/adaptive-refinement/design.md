# Adaptive refinement design

Agreed design for [issue #31](https://github.com/peterhut/ai-tools/issues/31).

## Agreed decisions

- **Cross-role conflicts.** When two roles disagree, identify the humans responsible for the affected choices, preserve both positions, and seek an explicit resolution. Neither role has blanket precedence. A person holding both roles can explicitly resolve the conflict. Continue independent work and pause conclusions that depend on the conflict. Use the existing [work item context contract](../work-item-context/design.md) for recording decisions and reconciling scope.
- **Independent refinement sessions.** A useful contribution from one role can complete that session while the item still needs refinement. A continuation handoff identifies what was settled, what remains, and whose decision is needed. A developer design handoff carries agreed outcomes, scope, domain rules, consequential constraints, and observable acceptance criteria, with internal design choices left to the developer. Apply the existing [readiness for implementation](../work-item-context/GLOSSARY.md) criteria to a tracked item before describing it as ready.
- **Problem discovery.** Establish the problem, affected people, desired outcome, and relevant existing capabilities. Investigate alternatives in proportion to uncertainty and consequence. Routine requests with enough evidence can move quickly. Costly proposals with weak evidence remain in discovery. Consider no change, process simplification, existing capabilities, agent assistance, deterministic automation, or new software when relevant.
- **Participation follows decisions.** The product owner leads purpose, scope, and priority. The architect leads system boundaries and consequential architecture constraints. A business analyst or subject matter expert leads domain semantics. A tester contributes acceptance scenarios, and a developer contributes feasibility. Seek input where the decision needs it. A person can cover several roles, and a routine change can be ready without separate signoffs from every role.
- **Boundary with developer design.** Clarify choices that constrain the outcome or acceptance, such as which system owns a record when that affects requirements. Carry forward agreed constraints and identify conflicts that affect the next step. Leave the API, migration strategy, and other internal design choices to the developer unless they are agreed constraints. Use architecture views if they clarify the boundary. Draw on the existing planning council for a consequential refinement choice when independent analysis could change the decision. The responsible humans retain authority.
- **Outcomes without engineering work.** If the accepted outcome is no change or an intervention that a process or capability owner can carry out, record the choice, evidence, and any owner or next action. Use a developer design handoff when the selected intervention needs engineering design.
- **Distribution.** Ship the skill through the Analysis plugin. Evaluate Microsoft 365 Copilot and Teams-started GitHub Copilot cloud sessions against their documented capabilities. The team has no environments available to verify those paths, so the [compatibility assessment](host-compatibility.md) records the documented behavior and gaps.

- **Stopping point.** Refinement clarifies conflicts and reduces risk enough to make the next step useful. Preserve uncertainty with its impact, the person who can resolve it, and the next action. Agreed requirements may support developer design while a consequential migration choice remains open. Use the existing readiness contract before announcing readiness for implementation or changing tracker state. A handoff carries context and does not authorize implementation.

See the [skill](../../plugins/analysis/skills/refine/SKILL.md) and [validation scenarios](scenarios.md).

## Wayfinder adaptation

The design for [issue #32](https://github.com/peterhut/ai-tools/issues/32) applies three practices from [Wayfinder](https://github.com/mattpocock/skills/blob/c31e1691f9d22911b0819d8bf8e4624fdf190a9f/skills/engineering/wayfinder/SKILL.md).

- Scan for prerequisites when consequential choices depend on one another. Keep routine refinement direct.
- Choose fact-finding, a prototype, or a conversation according to what would change the decision. The responsible human settles the consequential choice.
- Use an occasional linked refinement task for a concrete investigation or preparation activity that benefits from separate follow-up. Put its evidence on the task and keep the decision on the governing item. Link the task and name the affected decision in the governing item's checkpoint, subject to write authorization. Prefer an inline action when separate tracking would make it harder to find.

The existing governing item and its checkpoints give later sessions their starting point. Sessions follow the relevant evidence links and pick up the next useful activity. Core handles provider operations and keeps the existing scope authority.

Engineering Workflow `0.5.0` and Core `0.2.0` are minor releases for the new optional refinement task workflow.

## Outcome Hypothesis

[Issue #57](https://github.com/peterhut/ai-tools/issues/57) asked whether an owner can later judge from the refinement record if an improvement helped. Released records left out what would count against it, who judges it and when. `refine` now records an Outcome Hypothesis when an uncertain benefit could change the decision. It reuses an existing occasion to judge the result, or proposes a follow-up when there is none. What the agent suggests stays marked as proposed until the owner confirms it. Routine work is exempt. See the [evaluation](../../evals/refine/README.md).

Analysis `0.17.0` is a minor release for this behaviour.
