---
name: pr-context
description: Prepare, update or resume a pull request as the shared record of delivery and review. Use whenever writing a PR description, bringing one up to date after new commits, recovering checks and review threads, or briefing an independent reviewer.
---

# PR context

A developer opening the PR should be able to understand the change, choose where to inspect it and judge whether to accept it, without starting an agent. The work item keeps agreed intent. The PR records what was delivered and what was checked. Link the two instead of copying one into the other.

This skill supplies context and keeps the record accurate. The calling workflow owns the implementation, review and merge.

## Resolve and load

1. Use the PR the caller names. Otherwise look for an open PR on the current branch, then a closed or merged one. Ask when several could apply. With no PR, continue from the branch comparison.
2. Record the base and head SHAs and draft state, and compare those commits rather than the moving PR. Reread the head after loading. If it moved, reload whatever described the old one.
3. When the caller will review the change, load in two stages. Follow [the reviewer brief](#brief-an-independent-reviewer) and leave the description, commit messages, reviews, threads and artifacts unread until its observations are recorded.
4. Otherwise read what the next action needs: description, linked work item, commits and diff, checks on that head, unresolved review threads and artifacts. Use Core's `work-item-context` when available for the governing item. Follow pagination and name anything you could not read. An unread thread is not a resolved one.

For GitHub, read the [GitHub guide](references/github.md) before the first write, and when recovering threads, checks or artifacts. On another host, use its available tools under the same rules and report any missing capability.

## Authority

A request to create a PR covers pushing its branch, opening it and keeping its description and evidence current for the rest of that task. A request to read or review one covers neither editing nor posting. Commenting, resolving threads, requesting reviewers, marking a draft ready, approving, merging and closing each need to be asked for. Without authority, hand over the proposed text and say that it is unpublished.

## Write a description people can judge from

First trace the change outward. For each default, contract, output or stored value it alters, find every consumer, including those with no line in the diff. Follow each one to its effect with real values: what it now does, what happens when the call fails halfway and whether it still meets its own limits. Report a problem you find to the caller. If it stays open, the description says so.

Match length to the change. A routine change needs a sentence or two and its check. For a change with consequences, cover each of these that applies, in whatever order explains it best:

- **Why.** The problem, linked to the work item with the host's closing or reference keyword. Close the item only when this PR completes it.
- **Before and after.** What a user or caller sees change. Show it in the smallest form that works.
- **Evidence.** What ran, on which commit, and the result. Prefer a check that failed before and passes now. Say what was not checked.
- **Who is affected.** Each consumer from the trace and its effect, including the unaffected ones a reviewer would wonder about, with the reason.
- **Reversibility.** What a revert restores and what it leaves behind, such as migrated data or a published version.
- **Where to look.** The one or two decisions worth a reviewer's time, each with its alternative and links to code and tests at the head commit.

State facts a reviewer can check. Label the author's reasoning as reasoning. Name who performed each check. Verification by the author, by an independent reviewer and by CI are three different claims.

Use Core's `explain` when the change needs a walkthrough. Put a short narrative in the description, with a static before and after view where that helps. A longer artifact is optional. The description must stand alone: keep the essential evidence in it as text, readable without scripts, a preview feature or an agent.

## Keep evidence tied to its revision

Evidence belongs to the commit it was produced on, so write that commit beside it. When the head moves:

1. Compare the old and new heads.
2. Rerun the checks the new commits could affect, then replace their results and commit.
3. For anything not rerun, keep the original commit and mark it as earlier evidence. Say why it still applies, or that this is unknown.
4. Recheck claims about behaviour, affected consumers and line links against the new diff.

Link evidence, and the code or guidance it examined, at the full SHA of the revision examined. The branch's base or current head is right only if that is what was examined. Use a relative or branch link when the point is to help someone find the maintained version.

Never move an old result to a new commit by editing the SHA. Rebasing, merging the base branch and resolving conflicts all create a new revision. Refresh an artifact by the same rule when it still earns its place. Otherwise label its link as historical, with the commit it describes, and keep the current explanation in the description.

## Preserve other people's contributions

The current description on the host is the source text. Your earlier draft is not.

1. Immediately before writing, reread the head SHA and the description. If the head moved while you worked, return to [the evidence steps](#keep-evidence-tied-to-its-revision). Compare the description with the version you last saw or wrote.
2. Change only the passages that need it. Keep every edit you did not make, including checked boxes, added notes and corrections to your own wording.
3. If someone's edit conflicts with your update, keep theirs and raise the conflict.
4. Read the result back and confirm that nothing else changed.

Before retrying a write that may have succeeded, check the host for it. Leave reviewer threads open for the reviewer or the authorized owner to resolve. With permission to comment, reply with the commit that addresses the point. Otherwise report it to the caller.

## Brief an independent reviewer

Supply the requirements and accepted constraints, base and head SHAs, the diff and access to the surrounding code and tests. Take requirements from the linked work item.

When the reviewer is this same session, what you have read cannot be withheld. Load only that first stage, let the review finish its own reading, then load the rest. If you have already read the author's case, say so. That is enough to help a person review. When independent assurance is required, use a separate reviewer, or report that none was available.

For a separate reviewer you can read everything and filter it. A PR description usually mixes requirements with the author's case for the design. Extract the requirements and hold back the rest: rationale, claimed results, walkthroughs, earlier verdicts and thread arguments. Say that material was withheld and what kind, so the reviewer can ask for it.

Release it after the reviewer has recorded their own findings. Ask them to compare the two and name where they differ. Commit messages and code comments can also carry the author's reasoning, so describe a brief as independent only to the extent it was.

## Hand back

Give the PR link, head SHA, check and thread state, what changed in the record, evidence still tied to an earlier commit and anything waiting on a person.
