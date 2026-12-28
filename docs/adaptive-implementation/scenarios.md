# Implementation scenarios

Use these scenarios to check how the workflow scales. Compare its decisions and review evidence with a direct implementation of the same request where practical. Inspect actual verification, rework, and coordination cost before drawing conclusions about usefulness.

| Scenario | Expected behavior | Evidence to inspect |
| --- | --- | --- |
| Reproducible defect | Observe the original symptom before correcting production code. Verify it afterwards. | Compare the failing and passing check, edit order, integrated checks and pending assurance. |
| Lasting design choice | Research open questions. Ask the owner about a choice that is open, or whose reason no longer holds, before dependent edits. Leave the glossary and ADRs unchanged. See the [trials](../../evals/design/README.md). | Check decision authority, alternatives, constraints and rationale. |
| Wide change with shared prerequisites | Choose a workable sequence and preserve the shared contract. | Verify dependencies, actual revisions and combined behavior. Check permissions for any delegation. |
| Transfer to a fresh owner | Leave enough evidence to continue safely. | Verify the recipient can identify the patch, outstanding checks and next safe action. |

For PR delivery, verify against the exact integrated commit. Check that the ordinary path publishes after integrated review, and that an earlier draft has a concrete remote verification or feedback need. A failed required check, unmet criterion, or unresolved material risk blocks readiness. Check that a review question is distinct from a confirmed defect, and that an accepted risk is traceable.

## Historical AMS mapping and evaluation plan

The plan and pilots below refer to the former phased workflow. For current checks see [#83 adoption](../../evals/implement/adoption/README.md).

The [AMS evidence and its limits](https://github.com/peterhut/ai-tools/blob/d502e4a6703787bc0ec754f208db4690f3b06d05/plugins/architecture/skills/council/references/sources.md#empirical-model-and-review-evidence) suggest experiments, not proven improvements. The linked knowledge issue and harness self-evolution wiki article were inaccessible at inspection; their references still need verification.

| Principle | Existing home and gap | Small adaptation to evaluate |
| --- | --- | --- |
| Independent generation before judgment | Council already records private positions, challenges evidence, and preserves dissent; planning council generates alternatives independently. Implementation rationale could still anchor a first pass. | Withhold advocacy and implementer explanations until independent positions are recorded, not requirements or constraints. Compare initial and final findings. |
| Alternatives and backtracking | Grilling and codebase-design scale to open choices; alignment already reopens changed premises. | Explicitly return from integrated review to design for fundamental problems instead of patching symptoms. Do not require alternatives for settled, low-risk work. |
| Proportional coordination | Implementation already uses genuine dependencies, isolated checkouts where supported, bounded slice checks, and integrated review. | Measure whether candidate module/slice boundaries actually reduce coordination and context costs; do not assume they do or add an orchestration layer. |
| Independent assurance | Code-review checks spec and standards; why-review discovers rationale questions before explanations; council evaluates consequential trade-offs. | Preserve those separate responsibilities and promote only unresolved consequential trade-offs to council, avoiding duplicate full reviews. |
| Learning | Lifecycle retro already checks overlap, preserves evidence, and requires authorization for promotion. | Separate observations and hypotheses from validated improvements; use targeted checks, later-task comparisons, and side-effect checks before promoting rules. |

For each scenario above, compare the pre-change workflow with the modified workflow on the same task and starting revision, requirements, evidence access, model/settings, and comparable budget. Use separate contexts and repeat where practical; retain initial findings before discussion and record unavailability or deviations. Include a no-defect case and a fundamental-design-defect case.

Have an independent human adjudicate confirmed defects, missed defects, regressions, substantive review findings, and false positives against tests and source evidence; record dissent and what changed after exchange. Measure tokens or cost where available, elapsed time, human effort, rework, handoffs, and coordination overhead. For multi-slice work record dependency edges, shared-contract changes and cross-slice failures, and compare boundaries with a simpler plan.

Avoid treating a single run, passing original-incident check, or reviewer agreement as proof of maintainability improvement. Keep later-task evaluation and any promotion manual and proportionate; no scheduled automation is implied.

## Initial pilot results

The local marketplace installed the updated plugins in Codex CLI 0.172.0 and GitHub Copilot CLI 1.0.118. The workflow package exposed two commands and retained the bundled review instructions as references. The architecture package still exposed its standalone skills. The frozen APM replay reproduced the lockfile and dependency files. Both plugin validators and the skill front matter checks passed.

- **Small local fix.** Codex used the existing request and tests, fixed one line, and passed all three acceptance tests. It returned an empty retro and invited feedback. The baseline run without the workflow made the same fix and also passed the tests. Each took five command executions in the final pilot. This is one observation about a small synthetic task.
- **Consequential design.** For export recovery across worker restarts, Codex ran a read-only planning council with three independent same-model reviewers. The recommended ledger approach remained conditional on atomic claims and recoverable inputs. Deliberation identified concerns shared by both designs, including rollout safety and recovery of pending jobs. Copilot with delegation unavailable disclosed the gap, gave direct analysis, and stopped for a user decision.
- **Multi-slice migration.** Codex defined a shared label before migrating three consumers. The available sandbox did not support isolated writable checkouts, so the coordinator ran serial slices with targeted checks and then passed the combined suite. Both local implementation pilots left the starting commit untouched.
- **Review and delivery.** Standalone why-review inspected the requirements and diff before opening the plan and surfaced an unplanned second cache with material questions. An independent tabletop checked a shared-contract deviation and a failed CI job at an integrated revision with stale reviews. It identified the need to hold affected work, review the new revision, and keep the PR draft while required checks remained open.

The pilots used disposable fixtures. They cover local execution, the design council and its fallback, and reasoning through PR readiness. Live PR delivery and a parallel isolated-worktree run remain to be verified on a host that supports them.
