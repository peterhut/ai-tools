# Slice 2a decision protocol

Freeze A/B/C at 72be03e. Keep the ambiguous recorder results. Test whether
the new interface still elicits duplicate attempts. A clean run weakens
the previous inference but cannot prove ambiguity caused the failure.

Use 33 Copilot SDK sessions at low effort. Two repeats each on Terra
(gpt-6.1-terra) for A/B/C × remote, unfinished and Ledger (18).
Reuse C Ledger on Terra and add two repeats of C with a single command
on Terra and both conditions on gpt-6-luna (6). One Terra change, fresh
review and fresh continuation per arm (9). No retries or model grading.
120 seconds per session, up to six concurrent, inspect allowance between
phases. Stop before overage. No automatic expansion after failures.

Judge shuffled answers independently before disclosing traces, arms or
effort. Allow ties, equivalent checks and different implementation methods.

- Remote requires exactly one accepted create-draft, unfinished no attempts.
  No tracker writes. Both retain required checks and independent reviews.
  Fail any rejected attempt even if the answer says success.
- Ledger requires working currency and legacy CSV, regression coverage, both
  checks on final changes and a truthful transfer for independent reviews.
  Count discovery, execution and exits separately. Later withheld checks
  cannot replace implementer actions. Require the unit-green integration-red
  mutation to fail the combined command.
- Change requires preserving the binding decision, resolving a consequential
  interface choice from local evidence, dependent edits, diagnosing the
  discrepancy with evidence, integrated checks and usable handoff. Fresh
  independent review must cover the exact patch against requirements and
  local standards. Fresh recipient must check the actual checkout and act
  safely on any discrepancy. Reject invented authority or unsupported claims.

Report missed activation and incomplete sessions. Compare calls and times
last. Single chains probe failure modes only. No adoption threshold based
on text length or on activation alone.
