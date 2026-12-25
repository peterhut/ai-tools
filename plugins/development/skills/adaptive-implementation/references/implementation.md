# Plan and implement

Once shared design choices are settled, choose the smallest execution plan that makes verification and coordination clear. Use [slicing](slicing.md) to choose one stream or verifiable slices and identify genuine prerequisites.

For multiple slices, delegation or recovery, discover and use Core's `coordinate` through the host for ownership, dispatch, evidence, adaptation and transfer. Give it the aligned scope, delivery boundary and decision rights. Keep material decisions in the main conversation. If `coordinate` is unavailable, disclose the gap and coordinate locally, even when `work-item-context` is installed. Continue using each available skill independently. Confirm ownership and live changes before resuming. Settle shared work first, check file and contract overlap, and implement serially unless the host supports authorized independent work in isolated checkouts at known revisions.

The coordinator owns branch selection, commits, integration, PR timing and finalization under the aligned scope. A completed slice alone calls for neither publication nor issue closure.

For tracked work with the shared context skill available, refresh relevant requirements and decisions before consequential implementation or dispatch. The coordinator publishes authorized meaningful checkpoints from worker reports; workers do not independently publish tracker updates for the coordinated session. Independent sessions remain possible, and assignment is not a lock.

- **Dispatch.** Start each delegated slice with a fresh brief. Include only relevant decisions and their sources, the slice scope and exclusions, acceptance criteria, prerequisite revision, allowed changes and limits, verification and reporting expectations. Follow the host's actual delegation and checkout rules. Confirm each child can access the exact spec, source base and required artifacts, supplying inaccessible material directly where possible. Verify prerequisites on the actual checkout before starting dependent work. If safe independent work is unavailable, implement serially here.
- **Implement and verify.** Use the [testing guidance](testing.md) to choose checks before editing. For reproducible defects, observe the regression test fail for the reported symptom before fixing it. Read repository verification instructions. Run focused tests and applicable type checks as you go. Run the full applicable suite on the integrated revision, including required checks outside default discovery. Report blocked checks and leave the affected claims unverified. Consult the bundled [codebase design vocabulary](../../../references/codebase-design/SKILL.md) if a test interface is in question. Local review checks the slice's acceptance criteria, relevant tests and standards, and obvious local problems. A slice implementer may choose reversible details within scope. Escalate promptly on shared contract changes, materially invalidated assumptions, or costly decisions constraining other work. Hold affected work until decided.
- **Report and integrate.** Each delegated slice returns a **slice implementation report** with scope completed, change or commit reference, checks and results, consequential choices, deviations, invalidated assumptions, and open concerns. Check readiness and the current base before integrating. Integrate and verify prerequisites before releasing dependent slices. Keep evidence for integrated review. Reserve why-review, council as an implementation review, and retro for the integrated change.

Use commits needed to carry integrated work between isolated checkouts within agreed scope. Protect unrelated user edits, and keep source worktrees intact. Remove coordinator-owned temporary checkouts only after their work is safely integrated or accounted for.

Correct a slice that departs from an already settled requirement. Reopen the choice with the user only if correcting it would change a material premise or the aligned scope.

## Investigation during delivery

Research open decisions during design. To diagnose an observed failure at any stage, invoke the separately installed Analysis skill `investigate`
for the triggers in the main workflow. Pass the discrepancy, environment,
prior attempts and results, evidence, budget and authorized checks. Keep
obvious typos and simple compiler errors inline. If the skill is unavailable,
say so and use a bounded local check within existing permissions. Compare
predictions against observations and state what remains unknown.

Resume with the evidence and one outcome. For **Confirmed**, verify the
mechanism applies here before implementing an in-scope fix. For **Probable**
(a supported lead with material uncertainty) or **Inconclusive** (no
distinguishing evidence), use the next discriminating check or report the
gap before proceeding with dependent work. Continue unaffected work.
Keep decisions such as rollback separate from diagnosis. The finding grants
no remediation, deployment or incident closure authority. Reverify any fix
against the original symptom and the agreed acceptance checks.
