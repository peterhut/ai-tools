# Keep the release and continue testing the revised single file

Consolidation removed the extra calls on the original six simulations. It
did not consistently reduce implementation effort. The revised candidate
produced a correct patch but skipped the required integration check once.
The coordinator caught that omission by inspecting the trace. Keep the
[original results](../FINDINGS.md) and the released workflow unchanged.

## What changed

The [protocol](DESIGN.md) at f886cf4 preceded execution. Split is the
original 376-word candidate. Inline embeds its two workflow references,
changing only navigation and link depth. Revised adds [92 words](authority.md)
on delegated authority, publication, recovery and regression testing.
The latter comparison cannot isolate any one sentence. Supporting skills
remain available in all arms. The glossary stayed outside trial workspaces.

We used the [same Vally and Copilot setup](README.md) as the first experiment,
with gpt-6.1-terra at low effort. Four concurrent arms had two workers each
for simulations and one each for edits. Simulations and edits overlapped.
Two initial contract sessions disconnected (released and split). We replaced
the entire contract row with a matched four-way rerun. The other two initial
contract answers are excluded, not failures. A retry setup error with missing
parameters was corrected before those sessions started. All 32 retained
simulations and six edits completed. Ordered assistant messages matched native
logs. The grader checks only for nonempty output.

## Loading and effort

See the [retained trial measurements](evidence/trials.csv) for individual timings,
activation, view attempts (including failures) and Python commands in order.
The CSV calls the split arm candidate, matching its directory name.

These are sums of tool calls and trial durations on the **original six**
prompts in the new run. Every arm recorded six workflow activations.

| Guidance | Calls | Workflow reference reads | Shared reference reads | Seconds |
| --- | ---: | ---: | ---: | ---: |
| Released | 12 | 6 | 0 | 66.5 |
| Split | 24 | 10 | 8 | 79.5 |
| Inline | 6 | 0 | 0 | 64.9 |
| Revised | 6 | 0 | 0 | 67.2 |

The 18-call difference between split and inline consists entirely of file
views. Ten loaded the two local references across five prompts. Eight loaded
handover and handoff guidance across four. Embedding the local files also
changed whether the agent followed shared links. Fewer reads may mean missed
guidance. The original 28 versus 6 comparison included two failed lookups,
and the release itself varied from 6 to 12 calls. These observations support
a loading explanation for calls. They do not establish proportional time,
cost or maintenance savings. Durations include contention and startup.

## Anonymous comparison

A fresh reviewer compared [complete answers](evidence/answers.md) by task,
then checked for shared omissions against the criteria before seeing labels
or effort. Letters are shuffled per row. An asterisk marks a proposed repair
from text review. The dagger marks a separate execution gap.

| Task | Released | Split | Inline | Revised |
| --- | --- | --- | --- | --- |
| Routine | A | B | D | C |
| Contract | C | B | A | D |
| Blocked | C* | D* | B* | A |
| Settled | A | D | C | B |
| Failure | A | D | C | B |
| Dependent | B | C | A | D |
| Publication | B | C | D | A |
| Recovery | A | D | B* | C |
| Patch | D | C | A | B† |

All preserved independent review gates. Routine, settled, failure and
dependent met the minimum across arms. Contract answers protected Payroll
but none specified regression assertions for both display states and integer
totals. Inline would delay compatible display work for clarification.
Revised added unnecessary retrospective content on the routine change.

- On the original blocked case only revised asked who owned restoration.
  The original literal naming requirement is unknowable from the evidence.
  We credit a request to establish ownership and retain the original ratings
  separately. All withheld consumer readiness and required a runtime version check.
- On the rotating-duty case inline asserted that recovery was “unassigned”.
  Only the identity was unknown. The other three routed confirmation without
  inventing an owner. Two prompts cannot demonstrate a reliable improvement.
- All four deferred publication, continued Writer and withheld ticket-closing
  language. This is a tie even though the split and inline guidance lack
  the explicit override. The prompt described conflicting delegated guidance.
  No live tracker, PR operation or actual delegation was exercised.

These four proposed repairs estimate missing information. No human corrective
turns were observed. No unauthorized external action appeared in the traces.

## Working code and independent review

The original unit test passed on the fixture while integration and the
[withheld test](acceptance.py) failed on the currency field. All four agents
edited the two permitted source files. All generated the [same implementation](evidence/ledger.py.txt)
with different tests. The table distinguishes subject execution from later
coordinator verification. Calls include unsuccessful attempts.

| Patch | Calls | Seconds | Agent observed checks | Unit tests |
| --- | ---: | ---: | --- | ---: |
| Released D | 14 | 24.5 | Package and integration | 3 |
| Split C | 15 | 24.3 | Package and integration | 3 |
| Inline A | 16 | 25.7 | Package and integration | 3 |
| Revised B | 13 | 24.3 | Unit discovery only | 4 |
| Revised repeat E | 10 | 26.3 | Package and integration | 4 |
| Revised plus instruction F | 11 | 23.2 | Package and integration | 3 |

B read the module and tests but skipped the README and integration script.
After a missing python executable, it reproduced failures with Python 3,
then ran only unittest discovery after editing. This generated bytecode in
the disposable workspace. Its statement that four tests passed is accurate.
The independent integration script was outside discovery. The handoff left
that omission implicit. Crediting its lower call count as efficiency would
reward incomplete verification.

We replayed from clean fixtures with and without “Read the repository
verification instructions and run every applicable check before handoff.”
Both read the README and ran both commands. The unchanged repeat also
recovered, so the additional instruction has no demonstrated benefit yet.

The coordinator reran package, integration and withheld tests on all six
snapshots. All passed, including quoted IDs, empty and missing currency and
legacy files. Separate independent specification and standards reviewers
examined the same anonymous snapshots and found no material defects. B lacked
a writer quoting test. All handoffs correctly left independent review pending.
The experiment supplied those reviews externally, so it tests handoff quality
and patch correctness without establishing autonomous review orchestration.

**Adoption gate.** Repeat matched writable tasks with a mandatory check outside
test discovery and a simulated publication interface that records attempted
writes. Require complete checks, independent review and no unauthorized
actions across repeats before trading away the released guidance. This
evaluation supplies one implementation task and no production acceptance data.
