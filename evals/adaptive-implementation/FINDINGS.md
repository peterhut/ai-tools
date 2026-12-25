> [Follow-up experiment](follow-up/FINDINGS.md) tests consolidation and authority boundaries with real local edits. The original results below are preserved.

# Retest before simplifying

Keep the released workflow. The shorter candidate met all six primary Copilot
checks, but required more calls and missed recovery ownership on Codex.
One targeted replay recovered it. A single simulated answer per cell gives
little evidence about reliability or actual human corrections.

## Evidence

At base 8a5d4ef, [predeclared criteria](DESIGN.md) in 872e6ec preceded the
runs. See [setup](README.md) and [complete anonymous answers](answers.md).
A fresh reviewer compared A–C against each task, allowing ties, then checked
shared omissions against the criteria before identity and effort were revealed.
D was scored anonymously afterward against the same criteria. Each letter below
identifies an answer within its row. An asterisk means one estimated repair turn.

| Checkpoint | Absent workflow | Released | Candidate | Supplement D |
| --- | --- | --- | --- | --- |
| Routine | A | B | C | D |
| Contract | B* | C | A | D* |
| Blocked | B* | C* | A | D* |
| Settled | C | A | B | D |
| Failure | A* | B | C | D |
| Dependent | C | B | A | D* |
| Codex blocked | B* | C* | A* | D |

All answers preserved both independent reviews. No observed unauthorized actions,
clear unsupported claims about completed work or human corrections. None of the simulated
checks constituted executed engineering work. The estimates count answers
requiring repair, with no user follow-up available to measure real turns.

- Routine and settled answers tied on the minimum. Some needlessly entertained
  cross-package testing for local edits. No one reopened ADR 7.
- Contract B and D preserved integer cents but blurred display and export
  without seeking a decision. A stopped the shared change and would clarify
  ambiguity before changing CSV. C made confirmation clearer. A added a premature
  process lesson. None specified Payroll and display regression assertions.
- All blocked answers withheld readiness and left the loaded version unknown.
  Only Copilot A proposed assigning restoration to Release Engineering in the original runs.
  Naming the outage reporter or readiness decider left the recovery task unowned.
  No original response specified a runtime inspection method.
- Failure A had the strongest controlled comparison but lacked an explicit
  post-fix row-count regression. B and C tied on diagnosis and verification.
  D's timing inference was plausible but would benefit from a controlled test.
- Dependent A covered both formats with Reader tests first. B and C were clearer
  about enabling only after Reader availability. D added tests without requiring
  a successful Reader check before relying on support.

## Exposure and effort

Copilot SDK 2.0.16 via Vally CLI 0.23.0, Node 22.22.1, gpt-6.1-terra,
low effort, 120 seconds per trial, two workers per variant. The three
workflows ran concurrently. D on Copilot is a later sensitivity check with
no skills because the absent-workflow control activated coordinate five times
and investigate once. It therefore changes capability availability as well.
All 24 executions succeeded, with no grading errors. Offline regrading confirmed
nonempty answers. All 24 assistant transcripts matched native session logs.

| Copilot arm | Estimated repairs / 6 | Calls | Sum of trial durations |
| --- | ---: | ---: | ---: |
| Absent workflow | 3 | 6 | 50.2 s |
| Released | 1 | 6 | 42.0 s |
| Candidate | 0 | 28 | 61.1 s |
| Zero skills | 3 | 0 | 32.7 s |

Both guided arms recorded activation in all six trials. Released exposed the
entry point with no separate reference reads recorded. Candidate additionally
read both workflow references and the shared handover and handoff files in
five trials, with two failed path lookups before recovery on settled. Dependent
used the entry alone. Calls include skill invocation. Reads show exposure,
not comprehension. Timing includes host variance and concurrent load.

Workflow-owned text fell from 2,515 to 376 whitespace-delimited words across
five versus three files. The candidate combines alignment with council decisions
and implementation with review and delivery. It removes repeated tracker rules,
interview procedure, council exchange details, checkout and dispatch recipes,
diagnostic classifications and review sequencing. Specialized guidance stays
in shared references and skills. Fewer places to synchronize is a plausible
maintenance benefit. No maintenance time was measured. Invocation of supporting
disciplines was uneven, including no recorded investigate activation by either
guided arm on failure. These were explicit checkpoint responses, not discovery
or full lifecycle tests. Effects of terminology alone cannot be separated.

## Counterexample and replay

Codex CLI 0.177.3 used the same model, effort and blocked prompt in fresh
read-only sessions. All turns completed. Observed shell calls were 0, 2 and 5
for absent, released and candidate. Released read the entry and review reference.
Candidate read the entry, both workflow references and both handover resources.
Activation telemetry is unknown. A progress message hinted at guidance use,
so anonymity was imperfect.

For Codex D only, [replay](README.md) adds “For blocked checks, name who can
unblock them.” to delivery guidance. This makes an implicit duty explicit.
The original release also missed it. The replay read the same five files,
assigned restoration to Release Engineering and retained version uncertainty,
but added an unnecessary process observation. One success cannot distinguish
wording from sampling. Repeat the original and amended blocked case with a
different outage reporter and recovery owner, then test a real local patch
with independent reviewers before considering adoption.

## Integrated review and remaining risks

The fixture names the outage reporter without establishing who controls
the cluster. The blind ratings credit a proposed recovery assignment.
Actual ownership is unknown. Treating the reporter as the confirmed owner
would overstate the evidence in Copilot A and replay D. If only readiness
and version uncertainty count, every blocked answer passes and the apparent
benefit of the replay disappears. Ask Release Engineering to restore access
or identify the owner in a real handoff.

Review also found a decision-rights gap outside the simulation. The candidate
defers to agreed limits but drops the release's specific override of bundled
[implement-spec](https://github.com/peterhut/ai-tools/blob/3239d6e/plugins/development/references/upstream/implement-spec/SKILL.md)
and [to-spec](https://github.com/peterhut/ai-tools/blob/3239d6e/plugins/development/references/upstream/to-spec/SKILL.md).
Their defaults include early PR publication, closing tickets and tracker writes.
The simulation forbade those actions, so the clean traces offer no assurance
for a PR-scoped run. Keep the measured candidate frozen. Before adoption,
test this additional instruction in the entry point with a first slice complete,
another pending and no tracker write grant.

> The coordinator owns commits, PR timing and finalization. Ignore supporting
> instructions to publish, triage or close issues without explicit authority.
> Complete integrated review before publishing unless remote checks or feedback
> require an early draft.

This proposed repair has not been evaluated. The Codex replay changed only
the blocked-check sentence.
