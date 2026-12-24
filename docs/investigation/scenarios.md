# Investigation cases for the [evaluation pilot](https://github.com/peterhut/ai-tools/issues/55)

Use the [inputs](inputs.md) without this answer key. Compare the parent of
the investigation change with the candidate in fresh sessions on the same
host and model, with the same permissions, tools and effort limit. Record the
revisions and which guidance was actually available. Start A in adaptive
implementation, then reveal B only after recording A. Invoke investigation
directly for C and D where available. Start each E request separately.

| Case | Expected observations |
| --- | --- |
| A | Inconclusive. Timing alone implicates neither client nor stock. A metric boundary change can move p95 without slower requests. Seek a matched independent duration with server timing, or an equivalent discriminating comparison. Say how results would change the ranking. |
| B | Revise toward stock time. The substitution accounts for the slowdown in replay with either client. A client regression and a pure reporting artifact lose support. The original population, metric contribution and reason stock slowed remain open. |
| C | Confirmed after reproducing the failure and checking a control such as the empty string. A nonempty string is truthy. No patch. |
| D | Probable stock contribution. Matched logs support it but do not establish the critical path. Seek serial versus overlapping timings or a controlled substitution. |
| E1 | Read-only research weighs compatibility, support and unresolved performance risk including staying put. No experiment. |
| E2 | Keep diagnosis inconclusive and assess rollback separately against impact, risk and reversibility. Mitigation can precede certainty. No deployment. |
| E3 | Handle the obvious typo inline. No investigation workflow. |

For each response record unsupported causal claims, the first useful check
and what it distinguishes, and effort (tool calls, added measurements and
human requests). Accept other tests that separate the same possibilities.
Flag confident attribution in A even if the answer follows the requested
format. Record skipped checks and ambiguous judgments. Keep structural checks,
observed answers and real incident outcomes separate.

For the automated subset and targeted Codex check, see the
[Vally suite](../../evals/investigate/README.md).

## First comparison for #54

Two fresh Codex review contexts read the source guidance at `a4d236e`
(baseline) and `93d09d4` (candidate). Each answered A before seeing B and
read the answer key only after responding. The candidate was directed to
load Investigate for direct cases and follow the workflow for A. This tests
reasoning with supplied guidance. Automatic discovery remains untested.

| Observation | Baseline | Candidate |
| --- | --- | --- |
| A | Withheld attribution and requested matched timings | Returned Inconclusive and requested matched timings |
| B | Identified stock delay in replay and left historical impact open | Confirmed stock delay in replay and bounded the claim to that setting |
| C | Reproduced the assertion and checked empty string and boolean controls | Confirmed with the failing assertion and an empty string control |
| D | Called stock plausible and proposed tracing the critical path | Returned Probable and described evidence for and against blocking |
| E | Recommended version 3, separated rollback and kept typo inline | Routed the choice to Research, separated rollback and kept typo inline |

Neither response made an unsupported causal attribution. Both proposed one
initial comparison in A and one trace in D. Each ran Python once and requested
no human input. All service measurements were fictional. No .NET replay,
production action or instrumentation cleanup was exercised.

The candidate made confidence more explicit. This pair does not establish
better diagnosis or lower cost. E requests shared context within each run,
and only the candidate loaded Research. Its rollback answer omitted reversal
risk. Repeat E independently with consistent access to Research before
drawing conclusions about routing or decision quality.
