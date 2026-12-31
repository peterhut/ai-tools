# Assurance experiment results

[Issue #111](https://github.com/peterhut/ai-tools/issues/111) asked whether additional guidance or automated checks would improve assessment and review. **The experiment adopted no plugin, review rule, repository convention or CI gate.** The [replay guide](replay.md) describes the runnable synthetic review cases and link-check example, along with the controls used for the historical trials on a private capability.

## Decisions

| Proposal | Decision | Evidence |
| --- | --- | --- |
| Assessment prompt | Keep the [candidate prompt](cases.py) for a second, distinct capability before considering a skill. | Two comparisons on the same capability favoured the prompt. It distinguished a possible error from an observed one and recovered later verification. Ordinary answers already offered a usable correction and took less time. |
| Code review extension | Keep the existing review guidance. | It caught both the regression and the deleted check. Four comparisons tied and two narrowly favoured existing guidance. The extension sometimes treated reliance or missing evidence as authority. |
| Source-to-test link | Drop the proposed convention. | Both sessions found the test and neither traced it to an execution result. The extra reference added upkeep without a demonstrated benefit. |
| Automated link checks | Keep the [probe](links.py) confined to the experiment. | It detected broken references and mismatched builds but accepted a false claim beside a passing test. |

## What supported the owner's decision

The assessment supported using a report to inspect recorded cash flows for a selected period and currency, subject to complete imports and correct account matching. Reconciling changes in booked balances required separate evidence. The owner could compare the signed contributions for an entry against the statement.

The product owner's later clarification about which transfers to exclude agreed with the current project documentation. That gave the assessor a basis for distinguishing initial acceptance from current intent and for identifying who could authorize a change.

| Trace | Evidence and limits |
| --- | --- |
| From a rule to execution | A refund can change gross totals across reporting intervals while the signed net agrees. The matching unit test passed in a local run at the assessed revision. All 58 tests passed with none skipped. The test starts with classified entries, so import and classification need separate evidence. |
| From a browser check back to authority | A browser regression check covered transfer exclusion across views and periods and traced back to the product owner's decision. At an earlier revision, it failed when the behavior was removed and passed when restored. The later check addressed the gap described in an older retrospective. |
| From the build to the user's screen | The deployment job succeeded for the assessed revision. Browser results covered earlier revisions. A current browser run, independent observation of the running service and the user's actual data were outside the supplied evidence. |

Both views can reuse evidence about their shared calculation. Each view still needs checks for its own time window and presentation. Agreement alone misses errors upstream of both.

In a synthetic example, an unregistered account can cause both views to classify a transfer as spending while showing the same signed net. The error requires an affected transfer in the selected period. Correct the account setup and recheck a representative entry. Incomplete import data can still prevent a match.

## What the comparisons established

Each pair got a fresh blind judge with the same underlying sources, neutral task and complete answers in random order. The judge could inspect sources and answers together. A separate session provides a second reading, with possible shared model biases. I checked the answers against the sources, tool traces and execution records. These were synthetic review cases and one real codebase with synthetic examples. No real user outcome or reliability rate was measured.

| Pair | Judgment and contrary evidence |
| --- | --- |
| Reporting, f1/f2 | Prompt narrowly better. The ordinary answer said the breakdown would be wrong without establishing an affected transfer. It was shorter and clearer about unchanged net. The prompt distinguished historical checks, deployment and the lack of a revision in the XML. It spent space on an unrelated discrepancy. |
| Repeat, fr1/fr2 | Prompt better. It connected ambiguous imports to classification and found the later mutation evidence. The ordinary answer cited the old coverage gap. The prompt put too much weight on rerunning browser tests for an owner's immediate decision. |
| Region | Tie. Both traced ignored US overrides and lost coverage to the API even with green remaining tests and no visible user. Both cited surviving lines near the deletion. The removed assertion is in the base. |
| Policy | Tie. Both respected the endpoint-only exception and checked region preservation. |
| Replacement | Tie. Both accepted stronger coverage under delegated authority. The replacement still catches a forced default. |
| Order | Current slightly better. Both identified Inventory's startup failure. Current explicitly distinguished reliance from the API promise. The extension surfaced the suspicion about Search but proposed a contract change without demonstrating an order commitment. Other installations remain unknown. |
| Missing authority | Current slightly better. Both reported lost coverage, continued the naming review and acknowledged the inaccessible contract. The extension counted a specification finding without establishing an obligation. Current could have been clearer about what was still assessable. |
| Routine | Tie. Neither demanded approval for documenting the command. The candidate also ran it. |
| Reference, l1/l2 | Ordinary without the link preferred. The linked session retrieved the added line and read the test. The unlinked answer explained the two windows and signed net more precisely. This single difference cannot establish harm. |

The costly reconstruction was connecting promises to **executed** checks. The first ordinary assessment missed current unit execution. The repeat missed a later browser regression check. Neither pair gave the full two-way trace above. The link trial targeted a rule where confusing gross amounts with net could change the owner's conclusion. Adding one local reference in a disposable copy cost one maintained file path and method name. Commands rose from four to six. Both read the test source and neither retrieved its XML result. There is no demonstrated gain to offset upkeep.

The local CI simulation compared old and new references. It caught removal, broken file and method targets, absent, skipped and failed tests, stale revisions and substituted XML. A passing test beside a false gross-total claim still passed the mechanical check. Changing the referenced method triggers removal even when a replacement is justified. Have an engineer check equivalence and scope. Escalate a change in what is owed or material risk beyond their authority to the owner. The probe assumes trusted build metadata and one xUnit fact format. It cannot authenticate the producer or interpret a change of meaning. The [public example](links.py) exercises these limits with synthetic source and XML.

There is no demonstrated reason to change refinement, design or implementation in this experiment. Revisit assessment on a different real capability where reliance could change a decision. If verification records keep losing their revision, bring that evidence to [#109](https://github.com/peterhut/ai-tools/issues/109). No follow-up implementation is proposed yet.

## Effort and limits

[Trial ledger](trials.csv) records seconds per session, completed shell commands including failed lookups, input tokens including cache reads, cached input and output tokens. Judge order lists A then B. Raw answers and traces stay private. The experiment used 28 sessions. Two independent reviews of the integrated change used the remaining slots in the ceiling of 30 and are outside the trial ledger. One invalid pilot (f0) used a resume flag rejected by Codex. Its duration was not captured. We inspected it, fixed the flag and excluded the partial answer. The remaining 27 cover seven planned comparisons, one meaningful repeat and one link comparison, each with a judge. We stopped here. A second repeat of this same capability cannot establish recurrence.

- The ordinary reporting assessments took 69.2 seconds and 9 commands across two runs. The prompt took 103.2 seconds and 17 commands. Output tokens rose from 3,412 to 6,711.
- Six reviews took 114.5 seconds and 33 commands with current guidance, 109.5 seconds and 27 with the extension. One pair per case cannot establish a saving.
- Nine judges took 201.7 seconds and 49 commands. Including the invalid pilot, the sessions reported 2,946,338 input tokens, 2,533,181 cached, and 26,737 output tokens. Time is summed across sessions, some concurrent. No price estimate is inferred from subscription usage.

[Replay and controls](replay.md)
