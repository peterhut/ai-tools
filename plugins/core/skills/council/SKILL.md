---
name: council
description: Convene independent participants to deliberate on a consequential question, challenge each other's assumptions and report recommendations with remaining dissent.
disable-model-invocation: true
---

# Council

Run when the user explicitly requests council, or when a workflow they started
convenes one under their authority. Use it for a consequential question where
independent positions could change the answer, in any domain. A question that
evidence can settle needs investigation instead, and a question one capable
reviewer can assess needs only that reviewer.

## 1. Settle the mandate

Take these from the caller. Infer what the request already makes clear, state it,
and ask only for a gap that would change the outcome.

- **Question:** the decision or judgment needed, and the options already on the table.
- **Criteria:** what a good answer must satisfy, with known priorities. Label
  criteria you inferred. For the design of software, Review's `architecture-review`
  offers quality-attribute scenarios as criteria.
- **Evidence:** the sources everyone will use, pinned to versions or a stable
  snapshot. For a code change use immutable commits, or a frozen patch with its
  relevant untracked files. Preserve the source worktree.
- **Budget:** time, participants or spend. Check remaining capacity before each
  dispatch or wait and keep enough for the readout. Report overruns honestly.
- **Decision rights:** who decides, and what the council may do with its result.
  By default it recommends and the user decides.

Read [host execution](references/hosts.md) before dispatching. Use three separate
subagents unless the caller chooses otherwise. Prefer different capable model
families, disclose a same-model fallback and honor explicit model choices.

**Without independent contexts, there is no council.** Say so before giving any
assessment. Then offer your own single-perspective analysis, labelled as that, and
let the user decide whether the question waits. Several personas written in one
context are not independent positions.

The main thread moderates unless a fresh moderator is requested. Disclose relevant
authorship or prior advocacy.

## 2. Set the agenda and perspectives

Order the points that need deliberation by consequence and dependency. Participants
can amend the agenda. Give everyone the same factual brief and evaluation questions,
and give each a distinct perspective **before private preparation**.

A perspective directs scrutiny. It is not a priority of the user or a conclusion to
defend. Derive it from the question. For a venue change it might be attendees,
cost and organisers. For retries it might be reliability, resource use and
simplicity. Everyone weighs the whole question and may challenge their assignment.

## 3. Obtain private positions

Launch separate preparations without peers' conclusions or a preferred answer. Keep
requirements and accepted constraints in the brief. Withhold advocacy, such as a
proposer's persuasion or an implementer's rationale, until positions are recorded,
then share it for challenge.

Ask each participant for:

- Position, inspected evidence, assumptions and consequences across the criteria.
- The strongest alternative, or a condition that would change the position.
- Coverage, and agenda additions, challenges or gaps. None is a valid answer.

Preserve initial positions before revealing them. Merge duplicate points without
erasing different premises. New agenda items receive private preparation before
discussion. Record why any material point was excluded or deferred. **No material concern** is a valid outcome for a point and for the
whole question. There is no objection quota.

## 4. Deliberate

Before exchanging arguments, read the [deliberation guide](references/deliberation.md)
and follow its exchange and disposition rules. Give each material objection a
response and record what the exchange changed. Continue on progress until each item
has a disposition or the budget ends.

If evidence changes, distinguish versions and reassess affected items before
claiming that conclusions apply to the new one.

## 5. Check the account and give the readout

Apply the [fidelity checks and readout](references/deliberation.md#fidelity-and-readout)
before handing over recommendations. Preserve material dissent. Agreement among
participants, especially from one model, is not proof. Keep user questions for the
readout, then ask dependent questions only when needed.

An answer that selects an analyzed branch updates the recommendation directly. A
materially changed premise can reopen the affected items without restarting. Keep
the report in the conversation unless a saved one is requested. Acting on the
recommendation, recording a decision and publishing are separate tasks under their
own authorization. When a design recommendation may deserve an ADR, apply the
eligibility test in Review's `architecture-review` or the repository's own rules.

The [reference guide](references/sources.md) covers the precedents, evidence limits
and evaluation questions. These sources do not validate this complete workflow.
