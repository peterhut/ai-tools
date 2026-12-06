# Tracker configuration

Use `docs/agents/issue-tracker.md`, discoverable through the repository's existing instructions. The [template](../assets/issue-tracker.md) is plain Markdown, not a mandatory schema. On a setup request, adapt it to facts discovered from the repository and tracker and add a pointer in the existing AGENTS.md or equivalent. Keep credentials outside the file. Installing the plugin does not configure a repository or mutate its tracker.

Resolution order is the explicit task item, then explicit repository configuration for ambiguous references, then discovery hints such as Git remote. When hints do not settle the tracker or item, ask. An item without a known workflow mapping can still be read; establish that mapping before changing state. Configuration explains conventions and tool capabilities; it is not an implicit grant of mutation permission.

## GitHub example

```markdown
# Issue tracker

Provider: GitHub
Repository: https://github.com/example/widgets
Bare issue numbers refer to this repository; explicit item URLs identify their own target.

Use available authenticated GitHub MCP, CLI, or API capabilities.
The issue body is leading scope and acceptance; comments preserve decision history.

Workflow: use the existing labels phase:refinement, phase:ready, phase:in-progress.
Ready means agreed scope and verifiable acceptance with no blocking consequential choice.
Done means acceptance and the delivery boundary agreed for this task are met, then closed as completed.
Closed as not planned or duplicate is not Done.
Preserve unrelated labels. Confirm the named labels exist before changing them.

Obtain scoped write authorization for this task; implementing does not authorize tracker edits.
```

This example deliberately works without native statuses or Projects. A repository with supported native statuses can describe its mapping instead. Discovery must distinguish provider capability from the active tool's capability.

## Azure tracker with GitHub code example

```markdown
# Issue tracker

Provider: Azure DevOps Boards
Organization: https://dev.azure.com/example
Project: Widgets
Primary work item type: Product Backlog Item (Scrum)
Code: https://github.com/example/widgets
Bare item IDs refer to Widgets in this organization; the code remote does not choose the tracker.

Use available authenticated Azure DevOps MCP, CLI, or API capabilities.
Description and Acceptance Criteria jointly lead scope. Follow parent Features for relevant context.

Workflow: New = refinement; Approved = ready for implementation under our team's criteria;
Committed = in progress for tracking committed delivery; Done = completed; Removed = not planned.
Committed does not prove that coding has begun. Inspect actual work and review/verification evidence.
This mapping is our team convention; discover the project's states and rules before adopting it elsewhere.

Obtain scoped write authorization for this task. Patch against the revision last read.
```

For Agile, Basic, or customized processes, replace the example mapping with the existing project's convention. Additional review/testing stages remain visible. Missing distinctions call for clarification, not automatic process customization.
