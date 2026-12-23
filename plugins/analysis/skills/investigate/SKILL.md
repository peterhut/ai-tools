---
name: investigate
description: Explain unexpected behaviour during development, testing, deployment or operations. Use for debugging, unresolved failures, regressions and incident diagnosis when the user needs a cause or a way to distinguish explanations.
---

# Investigate

Start with the discrepancy. What was expected, what happened, where and
under which conditions? Distinguish reported symptoms from observations you
can verify. Use the caller's scope, evidence, budget and permissions.

Route by the requested result. For a choice between options, use Knowledge's
read-only `research` when available. It can propose a test. Missing data alone
doesn't turn a decision into debugging. For mixed requests, return the
diagnosis and decision assessment separately. Mitigation may be worthwhile
while the cause remains unknown. Neither question authorizes deployment.

## Follow the evidence

- **Simple failure.** Reproduce the smallest failing case, explain the
  mechanism and verify it with a control or changed input. Stop there if
  that explains the observation. Don't manufacture alternatives.
- **Competing explanations.** Rank plausible mechanisms by current support.
  Before testing, say what each predicts and what would count against the
  leader. Choose the smallest authorized observation that separates them.
  Hold other conditions steady where possible. Compare actual results with
  predictions, revise the ranking and explain which alternatives survive.
  Repeat only while another check could materially change the answer and
  fits the budget.
- **Complex or high-impact failures.** Build a timeline across affected
  components and environments. Link observations to sources and times,
  separate inferences and flag gaps, clock skew and changes in sampling
  or measurement. Compare with an unaffected path or period. Trace how
  triggers and contributing conditions produced the impact. A deployment
  preceding a symptom or a successful mitigation alone cannot establish cause.

Use existing evidence first. Within authorization, run targeted checks,
local reproductions or reversible instrumentation. Isolate temporary changes,
protect sensitive data, remove your probes and verify cleanup. Report any
residue. Reversibility alone grants no permission. If a check exceeds access,
cost or operational limits, report it as unrun and explain what result would
matter. Missing telemetry cannot rule out an event it would not capture.

## Return to the caller

Lead with one outcome for the discrepancy under investigation.

- **Confirmed** — evidence establishes the causal mechanism in the stated scope.
- **Probable** — evidence favors one explanation but material uncertainty remains.
- **Inconclusive** — available evidence cannot distinguish the possibilities.

Give the decisive observations and their sources, checks actually run,
remaining alternatives and limits on generalizing a reproduction. When
uncertain, identify the next useful check and how to interpret it. Keep
simple answers short. Hand permanent fixes to implementation. Returning a
finding neither authorizes remediation nor closes an incident.
