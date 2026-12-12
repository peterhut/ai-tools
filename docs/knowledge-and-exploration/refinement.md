# Knowledge and exploration across four issues

Core will provide three independent skills, Scout, Research and Curate, with Capture as a shared reference. Engineering workflows can use them as needed. See the [glossary](GLOSSARY.md) for shared terms.

## How the capabilities fit together

A unit can ask Scout what deserves attention, Research what the evidence supports, or Curate what should change in its maintained knowledge. Each can run independently. A handover gives the recipient the question or finding, why it matters, relevant evidence and uncertainty, and the result needed. The caller decides whether to proceed.

Each unit follows its [existing knowledge navigation](../adr/0007-keep-knowledge-navigation-with-the-unit.md). A team, domain or enterprise supplies its own purpose and constraints. The [unit responsible for the subject](../adr/0008-keep-knowledge-with-the-responsible-unit.md) maintains the answer within its mandate. The requester decides what that means locally. Skills report limits on evidence and authority. The caller handles organizational coordination, scheduling and communication.

## Agreed scope and implementation order

### [#46 Research and shared capture guidance](https://github.com/peterhut/ai-tools/issues/46)

Start with a question that matters to a decision and check existing knowledge first. Trace pivotal claims to sources, test applicability, seek counterevidence and consider retaining the current approach. Distinguish findings, existing decisions, recommendations and uncertainties. Stop when further evidence is unlikely to change the answer, its value no longer warrants the effort or the agreed budget is spent.

Research reads and analyzes existing evidence, including calculations. Where a new observation is needed, describe the smallest useful test, comparison and decision criterion for handover. Defer experiment execution and a general experiment skill. Independent subquestions can go to other people or agents under the original scope and budget. Continue unrelated work and reconcile the answers. Invite human input when it could change the inquiry without requiring a conversation before lengthy source review.

Return an answer suited to the recipient. Shared capture guidance helps preserve reusable evidence. Use the existing work item for local findings. Consider a dated report in the unit's knowledge repository for consequential, reusable or costly-to-repeat work, including negative results. Preserve conditions and reasons to revisit. Link to the report from the item. Publish only within scope, otherwise return the proposed output. Refer any needed maintenance to Curate.

### [#42 Curate](https://github.com/peterhut/ai-tools/issues/42)

Accept a specific finding or review an existing collection. Check ownership, evidence, applicability and overlap. Repair navigation, reconcile contradictions, consolidate, retire or leave adequate coverage alone. Follow repository conventions and permissions. Preserve the historical record. Use dated, attributed notes with links to distinguish factual corrections from changes in applicability. Keep annotations separate for immutable sources. Refer substantive uncertainty to Research.

Evaluate whether a fresh reader can find and correctly reuse an answer, recognize changed conditions and avoid repeating work. Discovery uses existing navigation. A federation map and a separate discovery skill are outside scope.

### [#45 Scout](https://github.com/peterhut/ai-tools/issues/45)

Compare the unit's purpose, capabilities and assumptions with internal and external developments, including older ones unfamiliar to the unit. Assess relevance and state coverage gaps. Prioritize the next inquiry using opportunity, risk of inaction, urgency and research cost. Use 1 (low) to 3 (high) per dimension with reasons, allow unknowns and explain overall priority. Use monetary estimates where defensible. Research may be needed to estimate adoption costs.

Use [work-item history for recurring scans](../adr/0006-keep-recurring-scout-history-with-the-work-item.md). Start with one item per unit linked to its knowledge. Group duplicate sources, distinguish previously surfaced findings from rejected ones and resurface only material changes. Leave the item quiet when nothing material changes. A one-off scan needs no tracker. Recommend a handover or revisit condition. Further research and tracker writes require appropriate delegation.

### [#47 Verify collaborative exploration in existing workflows](https://github.com/peterhut/ai-tools/issues/47)

Learning can follow from seeing a missed alternative and understanding its consequences. Use existing grilling and design guidance. Avoid prediction prompts, withheld recommendations and separate learning assessments.

Refinement can challenge the request, use Research where deeper evidence would help and conclude that no implementation is needed. Design compares plausible alternatives proportionately. Implementation continues valid agreed work and uses existing retrospective opportunities for worthwhile discoveries. Follow existing escalation rules when evidence invalidates an agreed premise. Verify behavior first and change workflow guidance only for observed gaps. See the [workflow evaluation](workflow-evaluation.md) for the observed decisions and interruptions.

## Shared evaluation

A platform team discovers an older managed service. Scout surfaces it once. Research finds that regional availability prevented adoption and records the evidence. A subsequent scan with unchanged conditions stays quiet. When availability changes, Scout explains the change and suggests reassessment. Research checks local policy and hands off a compatibility test if needed. Curate flags the earlier report's limitation and links the new evidence. A fresh reader can explain what changed and which decision remains open.

Repeat from the parent domain's perspective to check that the same evidence can raise a different question about responsibility. Also check a routine fix with no interruptions, a credible alternative that removes the need for new work, an inconclusive result, restricted source access and a read-only handover.
