# Choosing tests

Follow user and project requirements for test order, tools and coverage. Look
in README.md and AGENTS.md for commands and infrastructure. Use agreed interfaces
and choose routine test boundaries yourself. Ask when a choice materially
changes scope, cost or confidence.

Test observable behaviour through stable interfaces. Derive expected results
from requirements, worked examples or invariants independently of the code
under test. Scale coverage to the impact and likelihood of failure.

- For a reproducible defect, add a regression test and run it against the
  original code before changing production code. Confirm the reported symptom
  caused the failure. A setup error leaves reproduction open. Apply the fix
  and rerun the same test. If reproduction is blocked, explain why, gather
  available alternative evidence and state what remains unverified.
- For new behaviour, use a behavioural test that demonstrates the agreed
  result. Test-driven development can help explore an interface. Unless
  required, choose the sequence that fits the task.
- Before refactoring poorly covered code, use characterization tests to
  capture behaviour that must survive the change.
- Use contract tests where consumers rely on a shared interface, property-based
  tests where an invariant holds across varied inputs, or an integration test
  where correctness depends on how an external dependency actually behaves.

Report commands, results and the revision or patch state checked. Distinguish
your runs from later reviewer checks and identify skipped or blocked checks.
