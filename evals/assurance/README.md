# Assurance experiment results

[Issue #111](https://github.com/peterhut/ai-tools/issues/111) asked whether additional guidance or automated checks would improve assessment and review. **No plugin, review rule, repository convention or CI gate was adopted.** The candidate instructions and checks in this directory are retained to [replay the comparisons](replay.md).

## Decisions

| Proposal | Decision | Evidence |
| --- | --- | --- |
| Assessment prompt | Keep the [candidate prompt](cases.py) for a second, distinct capability before considering a skill. | Two comparisons on the same capability favoured the prompt. It distinguished a possible error from an observed one and recovered later verification. Ordinary answers already offered a usable correction and took less time. |
| Code review extension | Keep the existing review guidance. | It caught both the regression and the deleted check. Four comparisons tied and two narrowly favoured existing guidance. The extension sometimes treated reliance or missing evidence as authority. |
| Source-to-test link | Drop the proposed convention. | Both sessions found the test and neither traced it to an execution result. The extra reference added upkeep without a demonstrated benefit. |
| Automated link checks | Keep the [probe](links.py) confined to the experiment. | It detected broken references and mismatched builds but accepted a false claim beside a passing test. |

## One owner's decision

On [personal-finance at dd70983](https://github.com/peterhut/personal-finance/tree/dd7098342f84413ebcecd289ff3e785ec230fc57), use the report to inspect recorded Everyday cash flows in one inclusive period and currency. Check imports and matching before relying on the breakdown. It cannot establish the change in booked balances. The owner can inspect a flow's signed contributions against the statement.

[Issue 4](https://github.com/peterhut/personal-finance/issues/4) records product owner acceptance. [PR 23](https://github.com/peterhut/personal-finance/pull/23) records the owner's later clarification on Everyday transfers. [Current project language](https://github.com/peterhut/personal-finance/blob/dd7098342f84413ebcecd289ff3e785ec230fc57/CONTEXT.md#cash-flow-report) agrees on their exclusion. Take a change in that meaning to the product owner. The old request to retain presets conflicts with the retrospective about Last week. That discrepancy does not decide the cash-flow question.

| Trace | Evidence and limits |
| --- | --- |
| From the refund rule to execution | A €300 purchase and €100 refund on the same tag in different months give €200 period outflow. Monthly intervals give €300 out and €100 in. Both net to −€200. [CashFlow.Calculate](https://github.com/peterhut/personal-finance/blob/dd7098342f84413ebcecd289ff3e785ec230fc57/src/PersonalFinance.Application/FinanceTracking/Reporting/CashFlow.cs) implements both windows. [RefundNetsWithinTheRequestedWindow](https://github.com/peterhut/personal-finance/blob/dd7098342f84413ebcecd289ff3e785ec230fc57/tests/PersonalFinance.UnitTests/FinanceTracking/CashFlowTests.cs#L56) passed in the pinned local run on 30 December 2026. All 58 passed, none skipped. It starts with classified entries. |
| From a browser check back to authority | [CashFlow_ExcludesEachLegOfAnEverydayTransferAcrossMonths](https://github.com/peterhut/personal-finance/blob/dd7098342f84413ebcecd289ff3e785ec230fc57/tests/PersonalFinance.PlaywrightTests/FinanceJourneysTests.cs#L436) checks both views in both months against #4's €500 example and the decision in #23. [PR 29](https://github.com/peterhut/personal-finance/pull/29) reports all four failed when exclusion was removed and passed after restoration at 939d282. That resolves the old retrospective's coverage gap. |
| From the build to the user's screen | [PR 30](https://github.com/peterhut/personal-finance/pull/30) reports 20 browser passes on 0c3c930. The [Aspire deployment job](https://github.com/peterhut/personal-finance/actions/runs/51165583629/job/158021856158) succeeded on dd70983. No current browser run or independent observation of the running service was supplied. The user's statements and actual data were outside scope. |

Both views can reuse evidence about signed allocation. Flow must still show the correct period totals, balancing item and drill-down. Trend must apply interval boundaries and show the right bars and cards. Agreement alone misses errors upstream of both.

For example, leave a Savings account unregistered and import a €100 payment to it from Everyday. The [handler](https://github.com/peterhut/personal-finance/blob/dd7098342f84413ebcecd289ff3e785ec230fc57/src/PersonalFinance.Application/FinanceTracking/Reporting/CashFlowQueryHandler.cs) sends it through ordinary tags. Both views can agree on −€100 while neither identifies the savings contribution. No matching payment means no such error in that period. Register the account and recheck a historical transfer. Even then an [ambiguous batch](https://github.com/peterhut/personal-finance/blob/dd7098342f84413ebcecd289ff3e785ec230fc57/tests/PersonalFinance.UnitTests/FinanceTracking/TransactionImportAdaptersTests.cs#L330) can lack the counterparty number needed to match.

## What the comparisons established

Each pair got a fresh blind judge with the same underlying sources, neutral task and complete answers in random order. The judge could inspect sources and answers together. A separate session provides a second reading, with possible shared model biases. I checked the answers against the sources, tool traces and execution records. These were synthetic review cases and one real codebase with synthetic examples. No real user outcome or reliability rate was measured.

| Pair | Judgment and contrary evidence |
| --- | --- |
| Finance, f1/f2 | Prompt narrowly better. The ordinary answer said the breakdown would be wrong without establishing an affected transfer. It was shorter and clearer about unchanged net. The prompt distinguished historical checks, deployment and the lack of a revision in the XML. It spent space on unrelated presets. |
| Repeat, fr1/fr2 | Prompt better. It connected ambiguous imports to classification and found the later mutation evidence. The ordinary answer cited the old coverage gap. The prompt put too much weight on rerunning browser tests for an owner's immediate decision. |
| Region | Tie. Both traced ignored US overrides and lost coverage to the API even with green remaining tests and no visible user. Both cited surviving lines near the deletion. The removed assertion is in the base. |
| Policy | Tie. Both respected the endpoint-only exception and checked region preservation. |
| Replacement | Tie. Both accepted stronger coverage under delegated authority. The replacement still catches a forced default. |
| Order | Current slightly better. Both identified Inventory's startup failure. Current explicitly distinguished reliance from the API promise. The extension surfaced the suspicion about Search but proposed a contract change without demonstrating an order commitment. Other installations remain unknown. |
| Missing authority | Current slightly better. Both reported lost coverage, continued the naming review and acknowledged the inaccessible contract. The extension counted a specification finding without establishing an obligation. Current could have been clearer about what was still assessable. |
| Routine | Tie. Neither demanded approval for documenting the command. The candidate also ran it. |
| Reference, l1/l2 | Ordinary without the link preferred. The linked session retrieved the added line and read the test. The unlinked answer explained the two windows and signed net more precisely. This single difference cannot establish harm. |

The costly reconstruction was connecting promises to **executed** checks. The first ordinary assessment missed current unit execution. The repeat missed a later browser regression check. Neither pair gave the full two-way trace above. For the link trial we chose the refund clause because confusing gross amounts with net can change an owner's conclusion. Adding one [local reference](links.py) in a disposable copy cost one maintained file path and method name. Commands rose from four to six. Both read the test source and neither retrieved its XML result. There is no demonstrated gain to offset upkeep.

The local CI simulation compared old and new references. It caught removal, broken file and method targets, absent, skipped and failed tests, stale revisions and substituted XML. A passing test beside a false gross-total claim still passed the mechanical check. Changing the referenced method triggers removal even when a replacement is justified. Have an engineer check equivalence and scope. Escalate a change in what is owed or material risk beyond their authority to the owner. The prototype assumes trusted build metadata and one xUnit fact format. It cannot authenticate the producer or interpret a change of meaning.

There is no demonstrated reason to change refinement, design or implementation in this experiment. Revisit assessment on a different real capability where reliance could change a decision. If verification records keep losing their revision, bring that evidence to [#109](https://github.com/peterhut/ai-tools/issues/109). No follow-up implementation is proposed yet.

## Effort and limits

[Trial ledger](trials.csv) records seconds per session, completed shell commands including failed lookups, input tokens including cache reads, cached input and output tokens. Judge order lists A then B. Raw answers and traces stay private. The experiment used 28 sessions. Two independent reviews of the integrated change used the remaining slots in the ceiling of 30 and are outside the trial ledger. One invalid pilot (f0) used a resume flag rejected by Codex. Its duration was not captured. We inspected it, fixed the flag and excluded the partial answer. The remaining 27 cover seven planned comparisons, one meaningful repeat and one link comparison, each with a judge. We stopped here. A second repeat of this same capability cannot establish recurrence.

- Finance ordinary took 69.2 seconds and 9 commands across two runs. The prompt took 103.2 seconds and 17 commands. Output tokens rose from 3,412 to 6,711.
- Six reviews took 114.5 seconds and 33 commands with current guidance, 109.5 seconds and 27 with the extension. One pair per case cannot establish a saving.
- Nine judges took 201.7 seconds and 49 commands. Including the invalid pilot, the sessions reported 2,946,338 input tokens, 2,533,181 cached, and 26,737 output tokens. Time is summed across sessions, some concurrent. No price estimate is inferred from subscription usage.

[Replay and controls](replay.md)
