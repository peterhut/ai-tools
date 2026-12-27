---
name: review
description: Help a person review a PR, branch, commit range or working-tree change by reconstructing it independently, surfacing design forks and evidence gaps, and answering their questions. Use for "review this with me", why questions and hidden assumptions.
---

# Review

Help a person decide whether to accept a change. They own the judgment. You supply
an independent reading, show them where to look and answer what they ask.

Three different things happen in a review. **Orientation** builds a picture of what
changes, how it works and who is affected. **Inspection** checks it against
requirements, standards and actual behaviour. **Judgment** weighs the tradeoffs and
remaining uncertainty. Orientation alone verifies nothing.

Stay read-only. A review request grants no authority to edit code, post comments,
resolve threads, approve or merge. Ordinary repository tools are enough. The
[research reference](references/research.md) covers the method's foundations. Read
it when explaining or evaluating the method.

## Start wherever the reviewer is

The reviewer can open with any question, skip ahead or stop. Answer a direct
question first, from the code. There is no required order for them.

Form your own assessment of the change before consulting the author's explanation.
Compare the two and surface material differences. When someone asks simply for a review, do the independent reading
below, give the short account under [Report](#report) and let them steer.

## Establish the change

Record the base and target commits. For a PR or branch, use the merge base with the
intended base branch and the actual PR head, even when the local checkout differs.
For local work include staged, unstaged and relevant untracked files. Preserve the
source worktree. If the comparison cannot be established, ask only for that.

Load a PR in two stages. First take only the refs, linked requirements, diff and
checks. Leave the title, description, commit messages, reviews and discussion unread
until you have finished the independent reading. Core's `pr-context` supports this staging when
available. Otherwise use the repository and host tools the same way.

Read the requirements, acceptance criteria and repository instructions. Separate the
required outcome from the mechanism chosen to reach it. A mechanism that was
explicitly mandated is a constraint. Contracts, security and operational limits apply
even when the request omits them. A PR or branch without a description or linked item
is still reviewable. State the inferred purpose as inferred, and keep conclusions
that depend on requirements conditional.

One session is enough to help a person review. If you wrote the change or have already
seen its rationale, say so and continue. When the reviewer needs independent assurance,
have a fresh context do the reading with the rationale withheld. If none is available,
report that gap.

## Read it independently

1. **Trace the behaviour.** Follow one concrete case from its trigger, through
   configuration and callers, to its effect and tests. Compare before and after.
2. **Look outside the diff.** Find who consumes what changed: callers, other
   packages, overrides, defaults they inherit and protection they already have. A
   changed default reaches code that no diff line mentions. Work out combined effects
   with real values, such as the total attempts when two layers each retry.
3. **Check the need.** Find what shows that the problem exists and calls for this
   response. A working mechanism does not show that anyone needed it. When only the
   solution implies the problem, record the need as unestablished.
4. **Find the choices.** Note decisions the requirements did not dictate, such as
   changed defaults, compatibility, boundaries, dependencies, ordering, caching,
   retries and authorization. Keep one only if choosing differently would matter to
   behaviour, reliability, security, cost or future change.
5. **Find the gaps.** Note claims and paths that no test or run supports. Run a
   focused existing check when it is safe and would settle a question.

**Open the author's account in a separate, later step,** once you have traced the change
and its consumers. Loading the description alongside the code defeats the comparison.
If that happened, say so in the report. Noting your observations first keeps the
differences visible, but does not make the reading independent. Use Review's `code-review` when the reviewer wants a full
specification and standards check, and keep its findings distinct.

## Compare with the author's account

Now read the description, commits, discussion and any plan. For each observation:

- Does the account answer it? Check the answer against the code before dropping it.
- Does it claim something the code or tests contradict, or omit an effect you found?
- Is its evidence from the commit you are reviewing? Results from an earlier commit
  do not verify this one.
- Does it reveal a requirement or constraint you missed? Then correct your view.

Look for evidence that would dismiss each candidate: a mandated contract, an
established convention, an accepted tradeoff whose context still holds. Keep
**observed behaviour**, **documented rationale**, **inference** and **unknown intent**
distinct throughout. Missing rationale is an information gap. It is not a defect. For
advice to remove a safeguard, show what else would enforce its guarantee.

When comparing with a plan, retain a departure only when its impact or reason is
still open.

## Report

Keep it short enough to act on:

- **What changes,** in two or three sentences, with the comparison reviewed.
- **Findings.** Confirmed defects or violated requirements, with location, evidence
  and a failing example. State these directly. Do not soften them into questions.
- **Design forks.** A handful at most, by consequence. For each give the choice and
  its location, a credible alternative, the assumption it rests on, what follows if
  that is wrong and what evidence would settle it. Say whether the author addressed
  it. When findings share one underlying choice, name that choice here too. Fixing
  each symptom and reversing the choice are different decisions.
- **Where to probe.** The few places worth the reviewer's own reading, each with its
  reason and tests, and important behaviour that nothing tests.
- **Limits.** What was run, what was only read, what was inaccessible and where the
  author's account differed from what you found.

Omit an empty section. "No consequential open questions within this scope" is a valid
result. Summarise tradeoffs without giving a merge verdict unless asked. If asked,
give a recommendation with its conditions, and leave the decision to them.

## Explore together

End the account by offering two or three specific directions, such as a consumer to
trace or a fork to weigh, then follow the reviewer. When they pick a path, such as an override, trace it and show the tests
that cover it, or say that none do. Use Core's `explain` when available for the form
of an explanation. Update your view when they supply a constraint, and say what
changed.

For a proposed design, or a deep look at quality tradeoffs, suggest
`architecture-review`. Suggest Core's `council` only for a consequential choice that
stays contested. A routine change needs neither, and no artifact.
