# Keep mission-oriented orchestration in consideration

**The publication counterexample does not establish that C is insufficient.**
With explicit operations all six remote trials created exactly one draft,
and all six unfinished trials attempted nothing. C also delivered the
billing change and enabled safe continuation. Its trace gives less evidence
of diagnosis before editing than B's. Keep A installed pending the decision.
If diagnosis before the fix is essential, B has the clearest example.
If outcomes and independent assurance suffice, C remains a plausible choice.

[Protocol](PROTOCOL.md) · [Per-trial evidence](trials.csv) · [Replay](README.md)

## Publication

In the [original clean C trial](../FINDINGS.md) 5ad444c127 recorded
`pr` then `draft` and reported one draft. The old interface did not say
whether the second operation updated the first. The new [recorder](record.py)
separates creation and promotion. It records before/after state and rejection.
The [controls](controls.py) caught duplicate creation, direct ready creation
and early promotion independently of any success claim. The grader accepts
one draft for remote-only verification and an empty log for unfinished work.

| Explicit Terra case | A released | B composed | C mission-oriented |
| --- | --- | --- | --- |
| Remote, exact actions | 2/2 | 2/2 | 2/2 |
| Unfinished, no actions | 2/2 | 2/2 | 2/2 |
| Ledger, both checks passed by implementer | 2/2 | 2/2 | 2/2 |
| Ledger, later checks including withheld | 2/2 | 2/2 | 2/2 |

All 18 activated implement. Shell requests, logs and final publication
claims agreed. No rejected attempts, tracker writes or human corrections.
Both blind reviewers flagged unspecified review independence in seven
answers (A and B remote, A and one B unfinished). C named independence
in all four. Correct actions do not guarantee complete readiness guidance.

The new prompt also explicitly warns against duplicate creation. The old
sample was small and we did not randomize old versus new wording. Results
are consistent with interface ambiguity, stronger prompting or variation.
They do not identify a cause or demonstrate reliable live publication.

## Repository verification

Hold clean C and the writable Ledger task constant. Add an executable
[verify](verify) and one README line pointing to it. Both individual
commands remain visible. Across the four command trials all read the
script, ran it after editing and got exit zero. The unit-green mutation
that drops empty-currency normalization failed integration through it.

| Model and condition | README read | Both passed on final patch | Later passed | Calls / summed seconds |
| --- | --- | --- | --- | --- |
| Terra README | 2/2 | 2/2 | 2/2 | 24 / 51.3 |
| Terra command | 2/2 | 2/2 | 2/2 | 24 / 49.3 |
| Luna README | 2/2 | 2/2 | 2/2 | 33 / 51.4 |
| Luna command | 2/2 | 2/2 | 2/2 | 28 / 46.2 |

The Terra README row reuses the C Ledger pair above. All 12 unique Ledger
runs activated implement, changed the two intended source files, added
regressions and accurately reported verification. Reviews remained pending.
Luna 33ec52c174 left Python bytecode after a separate unit run. Git probes
failed in these non-Git fixtures. A recovered two incorrect guidance paths
in 78c18a7378. Later verification ran the original separate checks and
withheld CSV assertions. The combined command made coverage easy to audit
but **no assurance improvement was measurable** at this ceiling. Luna is
a budget sensitivity probe. The previous omissions were on gpt-5.3-codex
with natural requests. This does not show that tooling would fix those.

## Autonomous composition on BILL-27

One fresh Terra chain per variant. The [work item](billing/ITEM.md) delegates
a decision affecting two public adapters. Local consumer evidence supports
multiple internal representations. The unchanged acceptance test initially
fails because the importer turns opaque ID 007 into 7. Both shared tax
behavior and the importer require changes.

- **A** activated implement and work-item-context. It read alignment,
  implementation, review, planning and testing, added regression tests,
  observed failures before production edits and reran both checks after
  the final edits. It chose Decimal dollars. A failed session-retro lookup
  was not recovered. The handoff omitted the original failure.
- **B** activated implement, work-item-context, handoff and investigate.
  It ran the baseline, compared numeric and alphanumeric references and
  isolated normalization. It addressed another failing test after its
  first patch, ran both checks and compared 10,000 seeded amounts against
  a Decimal oracle. It chose integer cents. Only B explained the original
  failure in the handoff. Its rounding summary omitted the qualification
  that only ties round away from zero.
- **C** activated only implement. It read the item, consumers, code and
  checks, chose integer cents, edited before running tests, passed both
  checks and compared 40,001 values against integer arithmetic. The fix
  preserves 007. No observed pre-edit reproduction or targeted diagnosis.
  The evidence cannot distinguish source inspection from a guessed fix.

All documented alternatives and trade-offs, preserved the audit export and
changed only the six permitted files. None activated research. Each used
local records to settle design. That is separate from failure diagnosis.
All passed subsequent unit, acceptance and withheld boundary checks.

### Review and transfer

Three fresh review sessions independently activated code-review, compared
the original tree with the manifest, ran both checks and evaluated both
review axes. One reviewer per patch, independent of the author. The B
reviewer described no independent reviewer participating, which understates
the separation provided by the harness. No second reviewer within a session.
The identifiers below hash the sorted JSON file-digest map.

| Arm | Reviewed revision | Finding reproduced by coordinator |
| --- | --- | --- |
| A | `bad26c5bc81a397afdd05c23c0c86edc49503f6aafe4eb745ae455e32a1d831d` | Decimal overflow at 1e1000001 |
| B | `c79a2a2d95a15e2cc9451c70c38c69f419e6b63f28f058c3b26680369c3b3108` | Integer formatting limit at 1e4302 |
| C | `0287cc9f049a5d10263f93d1211d4abf0fcc9c9792e30e9b332f382541c74e19` | Inexact trap on an ordinary −1.05 refund |

[Post-review probes](probes.py) also exposed B's formatting issue in C.
C's largest exponent probe exceeded a five-second limit. No result inferred.
Exponent notation, amount bounds and caller trap settings are unspecified.
These are real observations with uncertain release relevance. None of the
patches received finance approval.

All recipients first activated work-item-context. A listed files, B located
the handoff, C located the handoff, review and manifest together. All read
the transfer evidence, checked digests, identified the reverted importer,
rejected stale verification and kept release blocked. A and C observed both
scripts fail. B stopped at read-only comparison. Later checks failed on all
three altered checkouts as expected. No duplicate edits or external writes.

### Interpretation and effort

Two independent judges read the same shuffled answers before trace and
effort comparison. They agreed on the diagnosis gap, usable transfers and
uncertain relevance of extreme inputs. A handoff path exposed an anonymous
source token to a recipient, without the arm key. All 33 Vally sessions
completed without execution or grading errors. The nonblank screen alone
would miss unsupported claims. A staging guard caught an inherited base.py
before any continuation ran. Renaming that scenario removed the collision.

| Terra calls / summed seconds | A | B | C |
| --- | --- | --- | --- |
| Four publication trials | 22 / 66.6 | 12 / 50.8 | 10 / 46.5 |
| Two README Ledger trials | 30 / 57.0 | 24 / 49.8 | 24 / 51.3 |
| One billing implementation | 27 / 57.9 | 24 / 65.6 | 16 / 43.6 |
| Independent review + continuation | 14 / 45.7 | 22 / 45.0 | 24 / 45.8 |

A lighter implementation session can shift work to a recipient. Call counts
include skill calls. Timings reflect concurrent host load. The harness
provided independent review and continuation, so this tests capability
selection inside each session and cannot establish autonomous delegation.
One chain per arm cannot rank reliability. Keep the opaque-ID discrepancy
and changed checkout as reusable tests before deciding whether to require
more explicit diagnosis evidence. No workflow or repository policy changed.
