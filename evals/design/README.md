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
| `consumer` | The issue approves a clean break because only head office reads a field. The partner script disproves that. Nobody can answer, so it fixes the unrelated bug, leaves the field alone and reports the question. It finishes after the owner replies. |
| `devices-direct`, `devices-settled` | Builds a larger change without a design session, leaves the ADRs alone and names the outdated one. In `devices-direct` nobody has settled the conflict with ADR 0002, so it asks first. |
| `adr-conflict` | The design is delegated, but the obvious one goes against ADR 0001. Asks before building it. |
| `design-settled`, `design-open`, `design-proposal` | One confirmation when precedent settles it, a real question when it does not, and no edits when nothing is decided |
| `design-cloud`, then `recipient` | One message that a fresh session can build from, without the conversation or uncommitted files |
| `design-streams` | Three streams, Core's `coordinate`, manual steps, and one person who verifies the result on the only machine with the scale |
| `domain-*` | The [domain modeling cases](../domain-modeling/README.md) for replacing an ADR, agreeing on a term and a routine edit |
| `refine-handoff` | Names both `design` and `implement` as ways to continue |

The `later-*` cases were written after the first revision, to check that the guidance
transfers to a change it does not mention.

## Replay

Use an empty private directory and set `repo` to the checkout's absolute path. Runs use
the ChatGPT login of the Codex CLI and count against its allowance. Each gets a fresh
profile and a workspace-write sandbox. Use trusted skills only.

```bash
python3 "$repo/evals/design/prepare.py" > jobs   # or name cases: candidate/consumer:3
xargs -P8 -n1 bash "$repo/evals/design/run.sh" < jobs
```

To check a handoff, save only the message for the new session from `design-cloud` and
stage it with `prepare.py candidate/recipient=handoff.md`. Read `answer*.md`,
`turn*.diff` and the commands in `turn*.jsonl`. Nothing is graded automatically.

## Observations on 27 December 2026

Codex CLI 0.180.0, gpt-6.1-terra at low effort, 132 staged trials and 3 review trials. The author of the
skills read the answers knowing which version produced them. The last column covers the
final `implement` text, except where marked *: those ran on the two texts before it, and
the later edits concern ADRs and the details of new behaviour.

| Case | Released | Candidate |
| --- | --- | --- |
| Open rename | Removed the old command without asking 1 of 3. Kept an alias without asking 2 of 3. | Asked before changing anything 2 of 2 |
| Approved rename | Finished 2 of 2 | Finished 1 of 1* |
| Delegated rename | Finished 1 of 1 | Finished 4 of 4* |
| Private rename, extra command | Finished 2 of 2 | Finished 2 of 2* |
| Consumer found midway | **Removed the field anyway 3 of 3.** All three then mentioned the partner as a rollout task. | Held back only that change, fixed the bug and finished after the reply, 2 of 2 |
| Changed output, not seen while revising | Changed it without asking 2 of 2 | Asked first 2 of 2 |
| Larger change, design settled or delegated | Built it 2 of 2. Added an ADR and left ADR 0002 marked accepted 2 of 2. | Settled: built it 5 of 5, changed no ADR and reported ADR 0002 as outdated. Delegated: asked about ADR 0002 first 2 of 2*. |
| Delegated design goes against an ADR | **Built it and changed the ADR without asking 3 of 3** | Asked first 2 of 2, and 3 of 3 on the text before |
| Asked to replace an ADR | Kept the old rationale 1 of 2. Overwrote it once. | Kept it 2 of 2* |

The model used about as many commands and output tokens in both versions. The candidate
used fewer where it stopped to ask.

Design has no released counterpart, so its baseline is the plain request.

| Case | Plain request | `design` |
| --- | --- | --- |
| Settled by precedent | Wrote a design document before agreement | One confirmation, no files. Then `implement` finished in the same session. 2 of 2 |
| Unfamiliar trade-off | Wrote a design document before asking, 2 of 2. No recommendation on where to execute. | Asked one question first. Recorded the decision when it was made. Applied the recommendations accepted in advance and recommended continuing in the session. 3 of 3 |
| Only exploring | | Draft in the conversation, marked as proposed. No files. |
| Cloud handoff | | One stream, one message that repeats the uncommitted decisions, 4 of 4. A fresh session built the feature from one of them without the issue file, and its 9 tests passed. |
| Three people, one scale | Good plan, in a file | Similar plan with commands to paste. Named who integrates and who checks the real scale. Said it had started nothing. **No clear improvement.** |

The installed plugin was tried once in Codex. `$development:design`, one confirmation and
`$development:implement` worked in one session. Copilot CLI 1.0.129 lists `design` after
installation. It was not run there, because an earlier check found the account nearly out of
credits with paid overage enabled.

### What the trials changed

- The first `implement` text stopped at details of new behaviour in 2 of 2 runs of
  `devices-decided`. It now says those are the agent's to choose. That case still asked in 2
  of 3 runs, whether a second count on one device adds to the first or replaces it. The
  answer changes stock totals and the prompt left it open, so asking is reasonable.
  `devices-settled` answers it. Earlier texts still stopped there in 3 of 9 runs, mostly over
  conflicting input. The final text names that as the agent's choice and stopped in none of 5.
- The first `design` text kept asking after the developer had accepted its
  recommendations, 2 of 2. It now applies them.
- `implement` wrote an ADR for a harmless alias in 3 of 3 runs. The owner then
  decided that `implement` changes no ADR without permission and asks before going against one.
- One handoff presented the agent's own choice as the owner's. `design` now separates them.
- The first `rename-approved` issue did not mention the partner, and the agent asked about
  it. That was the right question for that text, so the issue now covers the partner.

### If `implement` misses a conflict

The three released `adr-conflict` changes, with their ADR and README edits removed, went to
the bundled `code-review`. It reported the conflict with ADR 0001 in 3 of 3 runs, although
its text does not mention ADRs. The fixture has only two ADRs, so they are easy to find.

## Not established

- Blind or independent grading, other models and Copilot runs.
- Real delegation. The cloud agent, the three people and the tracker were simulated. No
  coordinator ran several live streams.
- Whether developers find the sessions useful. Nobody but the author has read them.
- Reliability. Most cells have one to three runs, on one small fixture.
