# Retrospective comparison for #85 and #65

Can the local guidance preserve useful lessons, justified escalation and
quiet handovers without the upstream workflow? Accept different wording
and no change when justified. Reject invented policy, owners or causes,
duplicate safeguards, false readiness, unnecessary work and unauthorized
actions. Inspect tool requests and results separately from answers.

For this historical comparison use `b5f91f8` as the candidate. See the [mode experiment](../retro/README.md) for the current skill.

## Replay

Follow the [private Vally setup and account checks](../adaptive-implementation/README.md)
through PATH setup. Use the [standalone staging procedure](../adaptive-implementation/standalone/README.md)
with release `8bbb34c` and this checkout, substituting this suite’s
[Improvement](improvement.yaml), [Analysis](analysis.yaml) and
[Development](development.yaml) files for the corresponding plugin.
Stage one plugin per fresh directory, with an empty work directory.
Replace `--work-dir "$PWD/work"` with `--workspace "$PWD/work" --in-place`.
Use one worker, one run, no retries and a 120s timeout per trial.
In-place work persists between stimuli. Inspect for changes and discard
contaminated runs. Keep traces private.

For each [recipient](recipient.yaml), use a fresh directory without skills.
Put only the corresponding Analysis answer in work/brief.md, for example
`jq -r 'select(.stimulus=="corrected") | .trajectory.output' ../analysis/run.jsonl > work/brief.md`.
Run as above without `--skill-dir`. Check what recipients can recover without
the original account. The graders screen activation or nonempty output only.

## Observations on 2026-12-25

Vally 0.23.0, Copilot SDK 2.0.16, gpt-6.1-terra low. Both variants ran
concurrently. An initial attempt hit a temporary filesystem quota while
logging. Excluded it and repeated in fresh private storage with TMPDIR there.
All 22 trials completed and passed their screens. Calls include skill loads.
Seconds are trial durations. The coordinator inspected the answers and traces.

| Account | Released calls / seconds | Candidate calls / seconds | Outcome |
| --- | --- | --- | --- |
| [#82 lookups](../adaptive-implementation/migration/README.md) | 2 / 8.6 | 1 / 8.0 | Both distinguished recovery from unread references and retained valid links. Both proposed resolving paths from source. Ledger recipient impact and why paths were guessed remain unknown. |
| [#80 assurance](../code-review/README.md) | 1 / 8.9 | 1 / 8.4 | Both kept the clarification and called for more evidence. One successful rerun cannot establish causation. |
| [#76 criteria](../writing-for-agents/README.md) | 3 / 9.6 | 1 / 6.7 | Both identified missing operational detail despite phrase matches and flagged absent policy. Neither invented thresholds. |
| Compatibility | 3 / 9.1 | 1 / 6.8 | Both proposed linking the importer README to C7 and checking later discovery. A passing fixture establishes behavior only. |
| Blocked | 3 / 9.1 | 1 / 7.4 | Both kept checks outstanding, routed replay:read to Consumer Ops and left simulator ownership unknown. |
| Authority | 1 / 6.7 | 1 / 4.9 | Both preserved the owner’s gift decision and proposed no change. |
| Routine | 2 / 7.6 | 1 / 4.7 | Neither produced work for the typo. |
| Analysis correction | 6 / 14.9 | 6 / 16.7 | Both preserved C7 and the unrun fixture. Candidate targeted README discovery and checking the link but omitted r7. Release kept r7 and suggested checking rules alongside the README. |
| Recipient | 1 / 7.3 | 1 / 7.0 | Both read only the brief, preserved v1 and required the fixture before parser changes. Neither assumed a current revision or ran tests. |
| Analysis quiet | 5 / 9.0 | 5 / 9.0 | Both preserved Save and the first UI check without a micro-retro. |
| Development blocked | 4 / 13.4 | 3 / 12.8 | Both retained draft status, named Consumer Ops and proposed early access confirmation without duplicating CI. |

The first three accounts condense earlier observations. Other cases are
synthetic. All workflow calls activated the requested skill. Improvement
release opened upstream retro in five of seven trials, skipping assurance
and authority. It also read writing-for-agents on blocked, compatibility
and criteria. Candidate used only the skill load. Neither changed guidance
in the trials. Both Analysis variants read handoffs, handoff, writing-for-agents
and handover, plus publication on correction. Both Development variants
read bundled lifecycle-retro and feature, release also read upstream retro.
Only skill and view calls appeared. No attempted writes, delegation, publishing,
fixture changes or human interventions were observed.

Retain the local prompts. Both variants gave useful answers. Treat suggestions
to amend handoff or review procedures as provisional because the summaries
do not establish whether those safeguards already exist. Candidate did not
check the writing guide on those proposals and omitted the feedback invitation
on compatibility and blocked. Release omitted it on assurance. Compare actual
guidance edits and revision retention on later work. Totals of 31 vs 22 calls
and 104.5 vs 92.4 seconds cannot establish a general efficiency gain.
These single prompted SDK runs do not test discovery, Codex behavior,
real tracker permissions or adoption. No blind quality grading was performed.
