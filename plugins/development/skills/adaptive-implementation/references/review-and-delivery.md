# Integrated review and delivery

Review the whole change in its surrounding system. Give each reviewer the same base, integrated change, and agreed version of the aligned spec. For PR delivery review a local commit on the coordinator's branch. For local-only work or when a commit is outside scope, freeze the relevant tracked diff and untracked files against an identified base without altering the source worktree. Ensure reviewers can actually read the evidence.

For tracked work with the shared context skill available, use its independent-brief guidance to separate requirements and accepted constraints from implementer advocacy in mixed tracker discussions. Refresh the relevant scope and evidence before delivery and checkpoint the result under existing write authorization. A PR delivery does not automatically make the work item Done: use its agreed acceptance criteria and delivery boundary, with separate authorization for state changes.

## Review

- **Specification and standards.** Read the bundled [code-review guidance](../../../references/review/code-review/SKILL.md) for both axes and independent briefs. Use the aligned spec and the same integrated revision or frozen snapshot for both. Report missing evidence and limits on independence. Keep findings local unless publication is separately authorized.
- **Rationale.** For consequential choices, use [why-review](../../../references/architecture/why-review/SKILL.md) in a fresh context when available. Start with the aligned spec, diff, and surrounding code. Hold back the plan's rationale, prior positions, and implementer explanations until the reviewer records independent discoveries. Then compare plan and implementation using the relevant ADRs, reports, and explanations. Promote consequential unresolved trade-offs to potential council agenda items.
- **Trade-offs.** When independent deliberation is warranted, use [council](../../../references/architecture/council/SKILL.md) on the integrated change. Reuse planning participants where useful for continuity, and add fresh scrutiny where prior commitment could obscure a material concern. Disclose prior involvement. Share evidence and address material objections using the [deliberation guide](../../../references/architecture/council/references/deliberation.md). Follow the [planning council fallback](planning-council.md) if warranted independent review is unavailable.

Resolve material findings, carry forward accepted decisions whose premises hold, and bring material changes in scope or risk back to the user. Record dissent with the findings. Put a lasting risk on the eligible ADR for the accepted decision, including why it was accepted and when to revisit. Fix an unmet acceptance criterion or agree a scope change. After fixes, identify the new version and reverify affected findings and checks.

If review exposes a fundamental design problem or invalidates a design premise, pause affected work and return to alignment or design rather than repeatedly patching symptoms. Investigate alternatives proportionately, involve the user when a material decision changes, and reassess dependent slices and integrated review against the resulting revision.

## Delivery

For an agreed PR, complete integrated review and local verification before publishing by default. Open a draft sooner when remote verification or stakeholder feedback requires it. This differs from [implement-spec](../../../references/upstream/implement-spec/SKILL.md), which can publish after the first slice integrates. Follow project branch and PR conventions. Describe the behavior change, verification, relevant decisions, and material risk in the PR.

Publish as a draft while required verification or material decisions remain. Mark the PR ready when required checks pass against the delivered revision and material findings are resolved. Failed required checks, unmet acceptance criteria, and risks awaiting a decision block readiness. Accepted trade-offs can proceed with material dissent recorded. Report any required verification still pending. Merge only on a separate instruction. For local delivery, report the verified change and its location.
