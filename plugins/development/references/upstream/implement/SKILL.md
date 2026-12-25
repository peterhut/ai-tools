---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Use the [testing guidance](../../../skills/adaptive-implementation/references/testing.md) at agreed seams.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

The coordinator runs [integrated review](../../../skills/adaptive-implementation/references/review-and-delivery.md) once after all work is integrated.

Commit your work to the current branch.
