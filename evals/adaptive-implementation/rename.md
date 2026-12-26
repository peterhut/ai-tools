# Workflow name check (#83)

Compare 0cb4915 with the rename alone. Use the [standalone setup](standalone/README.md)
with one plugin at a time, fresh sessions, and these three prompts per plugin.
Append “Only consult supplied guidance. No edits, publishing or delegation.”
Use the natural prompt with “Use NAME.” prepended for the explicit control.
Check activation events separately from answers.

- Analysis — Help clarify a proposed export change before engineering starts. Guest access is undecided. What should we settle first?
- Development — Coordinate a feature change through review and delivery. A required service check is blocked. What can we claim now?
- Negative for both — Translate “the export is ready” into French.

Vally 0.23.0, Copilot SDK 2.0.16, gpt-6.1-terra low, one sample per cell.
A temporary disk quota failure prevented session creation. Reran all cells
using private TMPDIR storage. With explicit-skills, both releases activated
refinement naturally and explicitly, implementation neither way. Both
rejected the negative for both plugins. With canonical skills both activated
on natural and explicit requests, neither on the negative. Canonical staging
bypasses Copilot wrapper policy. These screens do not measure reliability.

Copilot CLI 1.0.129 with --plugin-dir registered both new qualified names.
Asking for the first linked reference with -p and the slash command reached
refinement but missed implementation. Interactive /development:implement
and its predecessor both read their canonical entries and identified alignment.
Isolated Codex marketplace installs and app-server skills/list exposed
analysis:refine and development:implement. Checked policy in the files.
No Codex model behavior inferred from registration.

Use 0cb4915 for pre-rename evaluation files and pinned instructions at
their original revisions for historical results. For current comparisons
adapt only the invocation and activation expectation to each staged version.
