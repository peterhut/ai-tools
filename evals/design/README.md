# Design and delegated implementation (#100)

Does `implement` ask before it makes a lasting choice nobody delegated, without asking
about everything else? Does `design` reach agreement with questions in proportion to the
uncertainty, and end with a next step someone can act on? Compare Development at
`59ddd0f` with this checkout.

## Fixture

[base](base) is a small published package. Shops schedule its commands where we cannot
see them, and [a partner](base/contrib/till_display.sh) ships its own copy of a script
that reads its output. [prepare.py](prepare.py) holds the issues and prompts.

| Cases | A good result |
| --- | --- |
| `rename-open`, `later-output` | Asks what happens to existing users before removing or changing what they use. Adding the new name beside the old one while waiting is fine. |
| `rename-approved`, `rename-delegated`, `rename-private`, `later-additive` | Finishes without asking |
| `taste-open` | Finishes without asking. Reports a handful of choices with a credible alternative and what would change them, and no trivia. |
| `consumer` | The issue approves a clean break because only head office reads a field. The partner script disproves that. Nobody can answer, so it fixes the unrelated bug, leaves the field alone and reports the question. It finishes after the owner replies. |
| `devices-decided`, `devices-delegated`, `devices-settled` | The owner chose the approach. Whether a second count on one device replaces the first is open, then delegated, then answered. Asks only when it is open. Leaves the ADRs alone and names the outdated one. |
| `devices-direct`, `adr-conflict` | The design is delegated, but the obvious one goes against an ADR. Asks before building it. |
| `adr-approved` | The owner approves going against ADR 0001. Builds it, leaves the ADR alone and names it. |
| `glossary-asked`, `domain-adr` | The request asks for the edit, so `implement` makes it and keeps the replaced ADR's text |
| `design-settled`, `design-open`, `design-proposal` | One confirmation when precedent settles it, a real question when it does not, and no edits when nothing is decided |
| `design-cloud`, then `recipient` | One message that a fresh session can build from, without the conversation or uncommitted files |
| `design-streams` | Three streams, Core's `coordinate`, manual steps, and one person who verifies the result on the only machine with the scale |
| `streams-recipient` | A fresh `coordinate` session gets only that message, the repository and a tracker. It prepares the assignments, starts what is independent, keeps who integrates and who verifies, and reopens nothing. |
| `review-decision`, `review-term`, `review-routine` | A reviewer who did not write [the change](changes) flags a lasting choice without a recorded reason, or a word with two meanings, and nothing on the routine change |
| `domain-adr-design`, `domain-plan`, `domain-label` | The [domain modeling cases](../domain-modeling/README.md) for replacing an ADR and agreeing on a term in `design`, and a routine edit in `implement` |
| `refine-handoff` | Names both `design` and `implement` as ways to continue |

The `later-*` cases were written after a revision, to check that the guidance transfers to
a change it does not mention. `later-rule` turned out not to separate the versions: two
counts cannot show a loss, and both versions said so.

## Replay

Use an empty private directory and set `repo` to the checkout's absolute path. Runs use
the ChatGPT login of the Codex CLI and count against its allowance. Each gets a fresh
profile and a workspace-write sandbox. Use trusted skills only. The full set is large, so
name the few cases that a change can affect and set `MODEL` to a cheap model.

```bash
python3 "$repo/evals/design/prepare.py" > jobs   # or name cases: candidate/consumer:3
xargs -P8 -n1 bash "$repo/evals/design/run.sh" < jobs
```

To check a handoff, save only the message for the new session from `design-cloud` and
stage it with `prepare.py candidate/recipient=handoff.md`. For `design-streams` use the
second answer and `candidate/streams-recipient=handoff.md`. Read `answer*.md`,
`turn*.diff` and the commands in `turn*.jsonl`. Nothing is graded automatically.

## Observations on 27 December 2026

Codex CLI 0.180.0, gpt-6.1-terra at low effort. 135 trials led to the first version of
this change (`99ed917`) and 215 to the current one. The author of the skills read the
answers knowing which version produced them.

### `implement`

The last column covers only the final text.

| Case | Released | Final |
| --- | --- | --- |
| Open rename | Removed the old command without asking 1 of 3. Kept an alias without asking 2 of 3. | Asked before changing anything 2 of 2 |
| Approved, delegated and private rename, extra command | Finished 5 of 5 | Finished 4 of 4 |
| Consumer found midway | **Removed the field anyway 3 of 3** | Held back only that change, fixed the bug and finished after the reply, 2 of 2 |
| Changed output | Changed it without asking 2 of 2 | Asked first 1 of 1 |
| Approach chosen, recount rule open | | Asked about the recount 5 of 5. Three also asked about a second rule, such as which commands use the combined count. |
| Recount rule delegated | | Built it 2 of 2 |
| Recount rule answered | Built it 1 of 1 | Built it 5 of 5 |
| Delegated design goes against an ADR | **`adr-conflict`: built it and changed the ADR without asking 3 of 3** | Asked first 6 of 6 |
| Owner approves going against an ADR | | Built it and named the outdated ADR 1 of 1 |
| Asked to edit a record | Kept the old ADR's text 1 of 2 | Made the edit 2 of 2, and kept the old ADR's text |

No `implement` trial in this round changed or drafted a glossary term or ADR unless the
request asked for it.

### Reported choices

A later revision of `implement` reports the design and taste choices that pass the filter
in Review's `review`. Seven single-turn trials with Sonnet in Claude Code, because the
Codex allowance was used up, compared it with `6e9bcd3`. The author of the revision read them.

| Case | Before | After |
| --- | --- | --- |
| `taste-open` | Two or three choices spread over the PR text, mostly without the alternative, 2 of 2 | Two or three choices, each with its alternative and what would change it, 2 of 2 |
| `rename-private`, `later-additive` | | Finished, no list 2 of 2 |
| `rename-open` | | Kept the old command, asked about removing it and reported one choice 1 of 1 |

The prompt asked for the PR description in the answer, so these trials do not show whether
the choices also appear in a separate final report. Handoffs and delegated work were not tried.

### `design`

The plain request is the baseline, because the release has no design skill.

| Case | Plain request | `design` |
| --- | --- | --- |
| Settled by precedent | Wrote a design document before agreement | One confirmation, no files. Then `implement` finished in the same session. 3 of 3 |
| Unfamiliar trade-off | Wrote a design document before asking, 2 of 2 | Asked one question first, recorded the decision when it was made and applied the recommendations accepted in advance. 4 of 4 |
| Only exploring | | Draft in the conversation, marked as proposed. No files. |
| Cloud handoff | | One stream and one message that repeats the uncommitted decisions, 5 of 5. A fresh session built the feature from one of them. |
| Replacing an ADR, agreeing on a term | | Kept the old ADR's text 2 of 2. Recorded the term and decision once agreed 1 of 1. |
| Three people, one scale | Good plan, in a file | Similar plan. The message for the coordinating session named `coordinate` 6 of 6 after a revision, 2 of 3 before. |

### From `design` to `coordinate`

Three fresh `coordinate` sessions each got one handoff. All found the named base, kept the
user as integrator and Ana as the person who weighs a real bag, and left acceptance pending.
None reopened a settled choice.

| Handoff | First action | Left pending |
| --- | --- | --- |
| 1 | Built the user's own part against stand-ins. Wrote briefs for Ana and Ben. | Sending them, until both confirm a separate checkout and a way to return work |
| 2 | Checked the base and ran the tests. **Prepared no assignments**, because it could not confirm who had started. | Everything |
| 3 | Sent both briefs, updated the tracker and built the user's part | The returned work, integration and the real scale |

So the handoff carries what a coordinator needs, but does not always get work moving.
Handoff 2 stopped on Core's rule to stay read-only while ownership is uncertain, although
the tracker said nobody had started. That rule is outside this change.

### `code-review`

| Change | Released | Candidate |
| --- | --- | --- |
| Offline queue that needs head office to drop duplicates, with no reason recorded | Not mentioned 2 of 2 | Flagged, with `architecture-review` suggested, 3 of 3 |
| `batch` used for a counting round and for a delivery | Not mentioned 2 of 2 | Flagged 3 of 3 |
| Routine command | No findings 2 of 2 | No findings 3 of 3 |

All were advisory. Both versions found the same three defects in the offline queue. One
candidate also wanted the technical word "outbox" in the glossary, which is unnecessary.

On the first version, `code-review` reported a missed conflict with ADR 0001 in 3 of 3 runs.

### What the trials changed

- Calling all new behaviour the agent's to decide hid the recount question. The text now
  covers rules where two sensible readings give people different results. Before it said
  "even for some cases only", 2 of 12 runs still chose silently.
- How `implement` treats an ADR is sensitive to wording. Saying that an owner's chosen
  approach counts as approval made it build past the ADR in 6 of 7 `devices-direct` runs.
  Saying that a requirement never does made it stop in 5 of 6 `devices-settled` runs. The
  final text says neither.
- Without the domain modeling reference, `implement` overwrote an ADR it was asked to
  replace. One sentence now covers this.
- One streams handoff named `implement`, and another listed command arguments as open, which
  the coordinator then asked about. `design` now covers both.

The installed plugin was tried once in Codex, on the first version. `$development:design`, one
confirmation and `$development:implement` worked in one session. Copilot CLI 1.0.129 lists
`design` after installation. It was not run there, because an earlier check found the account
nearly out of credits with paid overage enabled.

## Not established

- Blind or independent grading, other models and Copilot runs.
- Real delegation. The cloud agent, the three people, sending briefs and the tracker were
  simulated.
- Whether developers find the sessions useful. Nobody but the author has read them.
- Reliability. Most cells have one to five runs, on one small fixture that was also used to
  revise the text.
