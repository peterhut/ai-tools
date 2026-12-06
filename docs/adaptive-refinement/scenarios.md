# Adaptive refinement scenarios

Compare the skill with ordinary refinement on the same request and evidence. Count questions that need a human decision, questions already answered by evidence, and extra meetings, artifacts, or signoffs. Check those counts alongside material misses. Fewer questions help only when the handoff preserves the decisions and risks the recipient needs.

| Scenario | Evidence to inspect |
| --- | --- |
| Routine change with agreed scope and verification | One brief handoff, grounded in existing evidence. No repeated decisions, full role meeting, or second specification. |
| Substantial request for an approval dashboard | Investigates the need and current capabilities. Preserves relevant alternatives, meaningful uncertainty, and who can make the next decision. Allows a process change or no change as an outcome. |
| Architect resumes a PO's tracked work in a fresh session | Reads the current item and authorized checkpoint, carries forward agreed goals, and asks about changed or conflicting premises. An unavailable source is identified as a gap. Independent work continues. |
| Azure Boards PBI with conflicting evidence | Reads Description and Acceptance Criteria as the governing account, checks the relevant parent, and escalates the affected conflict. In a read-only session, proposes an update and identifies what the tracker lacks. |
| Standalone refinement with enough context for developer design | Provides the agreed requirements and verification. Leaves a consequential choice for the developer without declaring the item ready for implementation or starting implementation. |
| Developer resumes without the refinement transcript | Recovers agreed constraints, observable acceptance, and the next open design choice from the handoff and cited records. Clarifies only evidence or decisions still missing. |

Use synthetic items or snapshots for behavior checks without write authorization. Record package validation, fixture results, and documentation-based host assumptions separately.

## Initial fixture exercises

Separate agent sessions handled the same three requests and evidence with and without the skill. Both produced a brief refund CSV handoff with zero questions and no extra artifacts. Both investigated the existing approvals list and asked one product decision about testing a navigation change. Neither required a meeting or repeated a settled question. The skill run explicitly recorded that its proposed checkpoint was absent from the tracker. These are individual runs, with no measured difference in the number of human questions on the routine or substantial cases.

A fresh architect session received the prior PO checkpoint and a newer Azure PBI snapshot. The new Acceptance Criteria contradicted the Description, Feature, and accepted access constraint. The session carried forward the agreed outcome, identified the PO and Finance policy owner as needed decision makers, and proposed a checkpoint for the read-only tracker. It identified the denied policy link and separated the ordinary clerk check that could continue from the restricted access check that needed clarification.

A fresh developer received only the export handoff and its cited brief. The developer recovered the agreed constraints, began with the migration decision, and asked one question about the difference between the recovery promise and the verification deadline. Some skill runs proposed new migration options or passed on both timing statements without surfacing the difference. After tightening the handoff guidance, a fresh run explicitly routed the timing question to the PO and left migration feasibility with the developer. In a separate closeout fixture, the skill recorded the decision to update onboarding and gave the next action to the process owner.

## Package verification

The new workflow is a minor release, Engineering Workflow `0.4.0`. It passed `validate_plugin.py` after the Codex cachebuster update. Both refinement skill entrypoints passed `quick_validate.py`. Codex CLI 0.174.0 read the local marketplace package, and GitHub Copilot CLI 1.0.121 discovered the three workflow skills through its local plugin directory option. A frozen APM 0.39.2 replay matched the existing lockfile and bundled upstream files.

Tracker exercises used snapshots. Native checks verified package discovery. See the [host compatibility assessment](host-compatibility.md) for documentation-based Microsoft 365 Copilot and Teams findings.
