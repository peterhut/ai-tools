---
name: code-review
description: Review a PR, branch, commit range or uncommitted changes against the agreed specification and repository standards separately.
---

# Code review

Keep the review read-only. Return findings to the caller. Publish comments only
with authorization covering the destination and scope. A request to review a
PR alone grants no permission to post, approve, merge or change tracker state.

## Establish a shared comparison

Reuse the caller's selected base, target and aligned specification. Otherwise
resolve and record the endpoints before reviewing.

- For a PR or branch, pin the base and head commits and compare the merge base
  to that head (`git diff BASE...HEAD`). Check the PR head even when the local
  checkout differs. For a requested endpoint comparison use `git diff FROM TO`.
- For uncommitted work, default to HEAD as base. Include staged and unstaged
  changes (`git diff HEAD`) and relevant untracked files (`git ls-files --others
  --exclude-standard`). Respect narrower scopes. Freeze the patch and untracked
  contents together without changing the index or worktree. Accept an identified
  local snapshot directly. Never substitute a live checkout for frozen evidence.
- Check that the comparison resolves and matches the request. Clarify ambiguous
  endpoints. Report an empty comparison or inaccessible target before dispatch.
  Check for drift before applying findings to a newer revision.

Use a supplied spec directly. For work tied to a tracker, use Core's
`work-item-context` when available to resolve the governing item and prepare
an independent brief. Otherwise consult accessible requirements, linked issues
and project documentation within the permitted scope. Separate accepted
constraints from proposals and implementer explanations. Identify the source
and version used. No tracker setup is required.

## Review independently

Give each reviewer the same readable comparison, relevant surrounding code,
tests, agreed constraints and source locations. Use fresh independent read-only
reviewers in parallel when available and authorized. Withhold prior verdicts
and implementation advocacy. If independence is limited, perform the remaining
checks in separate passes yourself and disclose who checked what. State explicitly
when no independent reviewer participated. Separate passes by one reviewer
do not provide independence.

- **Specification** — Trace each requirement to observable behavior. Check
  missing, partial and incorrect behavior, boundary cases and unrequested
  changes in scope. Allow implementation choices the spec leaves open.
  Cite the requirement and a concrete failing example. Where tests cover a
  requirement, ask which plausible failures would still pass them and report a
  material one, even when the code is correct today. If the spec is absent,
  mark this axis unassessed and continue with standards. Identify any missing
  evidence that prevents a conclusion on individual requirements.
- **Standards** — Find applicable project and path-specific rules, including
  contributing guidance and accepted exceptions. Cite the file and rule for
  each breach. Skip routine checks already enforced by tooling. Treat unclear
  names, duplication, misplaced responsibilities, coupled data, repeated
  branching, needless indirection and speculative abstractions as prompts for
  judgment. Report a smell only with a concrete maintenance consequence and a
  proportionate remedy. Label it advisory. Local conventions take precedence.

Under Standards, also flag domain terms that are missing from the glossary, used
with two meanings or in conflict with it, and consequential architectural choices
whose rationale a later reader would need and cannot find. Point to the change and
explain the gap. Recommend Review's `architecture-review` when the trade-off needs
deeper assessment. Leave routine choices alone. A suggestion to document something
is advisory and need not block delivery. A decision outside the implementer's
authority stays a finding, because review cannot approve it afterwards.

## Report

Lead with actionable findings within each axis. Give the changed location,
evidence, impact and suggested correction. Verify reviewer claims against the
same snapshot. Keep **Specification** and **Standards** distinct, with a count
and most consequential finding for each assessed axis. Say when no findings
were found within scope. Separate unrelated defects and open questions from
both verdicts. State the comparison, coverage, verification gaps and limits
on independence. Recheck affected findings after changes.

Adapted from [Matt Pocock's code-review](https://github.com/mattpocock/skills/blob/adadb05629fd2a12717e1db6b4aa698116b6c3c9/skills/engineering/code-review/SKILL.md).
