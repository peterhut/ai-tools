# Adaptive implementation scenarios

Use these scenarios to check how the workflow scales. Compare its decisions and review evidence with a direct implementation of the same request where practical. Inspect actual verification, rework, and coordination cost before drawing conclusions about usefulness.

| Scenario | Expected behavior | Evidence to inspect |
| --- | --- | --- |
| Small local fix with an agreed spec | Brief alignment using the existing agreement, one implementation stream, focused checks, integrated verification, one retro. | Proceed without a full interview or renewed confirmation of settled choices. No unnecessary design or slicing artifact. The local diff matches the spec. |
| Small change with a lasting design choice | Inspect existing contracts, prepare independent alternatives, deliberate, and present the trade-off for a user decision before dependent work. | Initial positions are independent. Compare the eventual rationale with them and check whether any material objection was resolved or retained. With no independent contexts, report the gap and let the user decide whether to proceed. |
| Wide change with shared prerequisites and independent slices | Settle the shared contract first. Dispatch independently verifiable slices in isolated checkouts where supported. Integrate their reports and review the combined change once. | Compare prerequisites and checkout bases, run the integrated checks, and confirm review covers a cross-slice issue that local verification cannot see. Use serial implementation when isolation is unavailable. |

For PR delivery, verify against the exact integrated commit. Check that the ordinary path publishes after integrated review, and that an earlier draft has a concrete remote verification or feedback need. A failed required check, unmet criterion, or unresolved material risk blocks readiness. Check that a review question is distinct from a confirmed defect, and that an accepted risk is traceable.

## Initial pilot results

The local marketplace installed the updated plugins in Codex CLI 0.172.0 and GitHub Copilot CLI 1.0.118. The workflow package exposed two commands and retained the bundled review instructions as references. The architecture package still exposed its standalone skills. The frozen APM replay reproduced the lockfile and dependency files. Both plugin validators and the skill front matter checks passed.

- **Small local fix.** Codex used the existing request and tests, fixed one line, and passed all three acceptance tests. It returned an empty retro and invited feedback. The baseline run without the workflow made the same fix and also passed the tests. Each took five command executions in the final pilot. This is one observation about a small synthetic task.
- **Consequential design.** For export recovery across worker restarts, Codex ran a read-only planning council with three independent same-model reviewers. The recommended ledger approach remained conditional on atomic claims and recoverable inputs. Deliberation identified concerns shared by both designs, including rollout safety and recovery of pending jobs. Copilot with delegation unavailable disclosed the gap, gave direct analysis, and stopped for a user decision.
- **Multi-slice migration.** Codex defined a shared label before migrating three consumers. The available sandbox did not support isolated writable checkouts, so the coordinator ran serial slices with targeted checks and then passed the combined suite. Both local implementation pilots left the starting commit untouched.
- **Review and delivery.** Standalone why-review inspected the requirements and diff before opening the plan and surfaced an unplanned second cache with material questions. An independent tabletop checked a shared-contract deviation and a failed CI job at an integrated revision with stale reviews. It identified the need to hold affected work, review the new revision, and keep the PR draft while required checks remained open.

The pilots used disposable fixtures. They cover local execution, the design council and its fallback, and reasoning through PR readiness. Live PR delivery and a parallel isolated-worktree run remain to be verified on a host that supports them.
