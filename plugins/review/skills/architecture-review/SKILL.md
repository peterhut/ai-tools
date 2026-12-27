---
name: architecture-review
description: Assess whether a proposed or implemented design earns its complexity and operating cost against the qualities the system needs. Use for quality-attribute tradeoffs, proportionality, credible alternatives and possible ADRs.
---

# Architecture review

Judge whether a design is a proportionate response to what the system needs. One
reviewer is enough. A correct, standards-compliant change can still cost more than
the quality it buys, and a complicated one can be justified.

Stay with design tradeoffs. Leave specification and standards checks to
`code-review`, guided exploration of a change to `review` and long-term codebase
health to `assess-maintainability`. The result is advice. Changing code, saving
documents and posting comments each need their own authorization.

## 1. Fix what is being assessed

- **Proposal.** Identify the document version, the decision it asks for and the
  current system it would change. Label claims about unbuilt behaviour as
  predictions.
- **Implementation.** Pin the base and target commits, or freeze the working-tree
  change including relevant untracked files. Preserve the source worktree.

Read the requirements, accepted constraints, glossary, relevant ADRs and enough
surrounding code to see callers and operating context. Ask only for missing input
that prevents identifying the subject. Disclose any part you had in the design.

For an implementation, list the consequential choices from the requirements and
code before reading the author's rationale, then check your list against it. An ADR
or comment added by the same change is rationale, so leave it until then. For a
proposal the rationale is part of the subject, so test it.

## 2. Frame what the system needs

Pick the few choices whose consequences would matter if they went the other way.
For each one establish:

- **Quality driver:** the need, constraint or priority the choice serves, with its
  source. An unsourced driver is an assumption.
- **Scenario:** a concrete situation, the conditions and the response required. For
  example, "the ledger times out while a payment job runs and the job must finish
  within its 30-second deadline". Mark unknown thresholds as unknown.
- **Approach:** the mechanism chosen and the protection already present.
- **Tradeoff point:** the qualities and costs that pull against each other here.
- **Sensitivity point:** the parameter or assumption whose change would flip the
  assessment.

## 3. Weigh the alternatives

Compare the approach with credible alternatives that meet the same obligations,
including keeping current behaviour or using what already exists. Consider the
required quality together with complexity, operating burden, resource use and the
cost of changing course later.

Look for evidence against your own view. Work examples through with real values,
such as the total attempts when two layers retry. Run a focused check when it is
cheap and in scope, and keep its command, revision and result. Before advising
removal of a safeguard, show what would still enforce its guarantee.

Separate observed effects, documented rationale, inference and unknown intent.
When a missing requirement decides the outcome, give the conditional branches and
name the question and who can answer it.

## 4. Report

Lead with the overall assessment and the choices that matter, ordered by
consequence. For each give the scenario, the tradeoff with evidence, the strongest
alternative, your recommendation and what would change it. State the subject and
revision, coverage, gaps and that one reviewer made the assessment. "Proportionate,
no material concern" is a complete answer.

Suggest Core's `council` only when a consequential choice stays contested, or the
stakes justify independent positions, and explain what it would add. The user
decides whether to spend it.

## Propose an ADR only when it earns one

All three must hold: meaningful cost to reverse, surprising without context, and a
genuine tradeoff among alternatives. Draft one to three sentences with the context,
proposed decision and reason. Mark it as proposed and label unconfirmed rationale.
Follow the repository's conventions and save it only when asked.

The [reference guide](references/sources.md) records where this method comes from
and what it does not establish. Read it when questioning or evaluating the method.
