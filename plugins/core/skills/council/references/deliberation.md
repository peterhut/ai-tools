# Deliberation records and turns

Read when starting item discussion or resuming a suspended item. The structure below
is a compact working brief, not a mandatory user-facing form or a finding quota.

## Item and private preparation

An agenda item identifies the choice, the criteria it affects, a concrete situation
or unknown requirement, relevant evidence, and a meaningful alternative. Record
observed facts separately from inferred rationale or historical intent.

A private task brief can say:

> Assess item A against evidence snapshot S at the supplied paths. Your council
> perspective is P. Evaluate it against the shared criteria and situation,
> including costs under the other criteria and simpler alternatives. Inspect
> relevant evidence read-only. Return your assessment, evidence, assumptions,
> strongest alternative or condition that changes your assessment, inspected
> coverage, and agenda additions/challenges or none. No peer positions are supplied.
> No material concern is a valid result.
> Investigate inspectable facts; preserve unknown user premises for the moderator.
> Do not change the subject under assessment, ask the user, or dispatch additional agents.
> This is a council assessment. Do not invoke other review or council skills
> unless the moderator names one.

The moderator assigns emphasis, not a position to defend. Capture private positions
before sharing peer results. Agenda amendment is an explicit preparation output;
it does not require another complete assessment.

## Exchange

For each material tension:

1. **Explain:** reveal the prepared positions and evidence.
2. **Challenge:** identify a concrete consequential objection and a respondent.
3. **Answer:** the respondent investigates or explains the tradeoff; return its
   answer to the objector for response, concession, revision, or reasoned dissent.
4. **Disposition:** record what is established, what remains disputed, and what
   evidence or user premise would change the assessment.

A continuation brief includes the item and snapshot, common facts/criteria, the
recipient's preserved position and perspective, relevant peers' actual positions,
the objection and replies, changes and reasons, and the specific next contribution.
For example:

> R2 claims upstream replay prevents permanent loss, citing ledger.py and its
> replay test. R1 objects that acknowledged work may be marked complete before
> a failed delivery is queued. Investigate that acknowledgment window against
> snapshot S and answer R1's objection. Retain your earlier assessment separately,
> name any evidence/rebuttal causing a revision, and state remaining uncertainty.

Return the answer to R1. A new unrelated review is not a reply. Name the evidence,
rebuttal, or changed premise behind each revision or concession. Repeated support or
a majority does not verify a disputed claim. Label substantive moderator claims and
give them the same scrutiny.

When a reviewer runs a probe or benchmark, retain the command, reviewed revision,
conditions, and result so another participant can trace the empirical claim.
Keep generated artifacts within the allowed scratch scope and configure temporary
paths for checks that write. An untraceable measurement is not an established fact;
withdraw it as support rather than presenting plausible numbers as evidence.

## Classification and completion

**Fact:** investigate incompatible claims about what is true or what a source says.
If evidence cannot be obtained, state that limitation rather than guessing.

**Missing user premise:** search the available requirements first. If an unstated
requirement or preference changes the outcome, suspend that conclusion. Record
useful conditional branches and the exact missing premise; continue other items.
An assigned emphasis does not supply the missing system requirement.

**Substantive dissent:** shared facts and constraints leave a defensible difference
in tradeoff assessment. Preserve its rationale and consequences, including what
would change it. Evaluate compliance against the current requirements and present
proposed changes to those requirements as advice. Reopen an accepted decision only for a
named change in context or assumptions.

Before continuing, name the unresolved claim and expected new contribution. After
the exchange, record what actually developed. Continue on material evidence, answers,
alternatives, or reasoned revisions. Close exchanges that repeat positions or reach
an understood tradeoff. Use progress as the stopping criterion within the caller's
or host's budget.
A user-only premise suspends the affected conclusion until the final readout.
When a resource limit ends work, report material deferrals and unfinished exchanges.

No material concern, justified complexity, conditional advice, substantive dissent,
and suspension are all valid results. Support every material conclusion with evidence,
assumptions, and a meaningful alternative or countercondition, even when unanimous.
Close an agreed conclusion once it meets that bar.

## Fictional example

This one concerns software. The same exchange works for any question with shared
criteria and inspectable evidence.

A PR adds a durable retry queue. Its drivers do not document a restart guarantee.

- Reliability/availability preparation finds that local persistence survives a worker
  crash and conditionally supports it for independently durable accepted work.
- Performance/resource preparation finds that an upstream durable ledger can replay
  unfinished jobs and questions duplicate storage and writes.
- Modifiability/operations preparation identifies schema migrations and queue recovery
  procedures, and asks what recovery delay is acceptable.

The first objection concerns whether upstream replay covers acknowledged work.
Inspection resolves the acknowledgment path but finds no recovery-time promise.
One reviewer revises a permanent-loss claim in response to that evidence. Another
maintains that recovery delay could justify local persistence.

Close the factual issue. Suspend the unconditional recommendation on the missing
recovery requirement; preserve the conditional durability argument and its costs.
The readout explains the narrowed issue and asks about the required recovery behavior.
If the answer selects an analyzed branch, update directly; a changed contract can
reopen only this item. None of these invented facts describes the current repository.

## Fidelity and readout

A reviewer checks the draft account for material omissions or misrepresentation.
Each retained material dissent's originator checks that it is portrayed accurately.
Correct any misrepresentation. If a check is unavailable, preserve the recorded
objection and disclose the unchecked portrayal.

Lead with the central tradeoffs, strongest arguments, traceable evidence, why
positions changed, and meaningful remaining dissent. Keep the scope and snapshot,
actual roster, relevant prior involvement, material coverage gaps, exclusions,
deferrals, conditional branches, and missing premises discoverable.

Give recommendations with reasons and conditions, leaving decisions to the user.
For each necessary question, explain its consequence and give a recommendation when
the evidence supports one.
