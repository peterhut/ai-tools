# Coordination scenarios

[Coordinate](../../plugins/core/skills/coordinate/SKILL.md) extends Core's continuity responsibility to arranging work across roles. This follows the [role split](https://github.com/peterhut/ai-tools/issues/49). Any role can coordinate. The shared decisions are who owns a result, when to dispatch, which evidence releases a dependency and how to recover. [Work item context](../../plugins/core/skills/work-item-context/SKILL.md) owns provider reads and writes. The role workflow selects the investigation or implementation method and independent assurance. [ADR 0004](../adr/0004-keep-material-implementation-decisions-in-the-coordinator-thread.md) keeps consequential decisions with the human.

## Worked fixtures

These are walkthroughs with illustrative revisions. Use the same inputs with and without Core to check the decisions. No live tracker changes are required.

### One session

A maintainer authorizes a local correction to a help example and asks for the help snapshot to match. Compare the rendered example with the agreed command and run the snapshot check. Return the diff and result at the checked revision. Stop there. No worker, ticket, handoff or extra review is needed. A consequential change to the command's meaning would still trigger Development's design decision rules even for a one-line diff.

### Adapt during implementation

An owner authorizes a PR for a CSV export, retaining merge and release authority. The schema must land on the integration branch before the writer and importer can use it. Verify the header contract on integrated revision `s1`. Give the writer and importer separate checkouts at `s1` and ask each for its commit and round-trip cases. Neither may publish.

Both report that their edits regenerate the same registry. Pause those writes, preserve their diffs and move registry generation and both registrations to one owner. The other owner keeps building malformed-input cases against the agreed schema. This removes one concurrent writer while retaining useful parallel work. If the cases reveal that empty and absent values need distinct meanings, present the failing example once to the product owner. Recommend preserving the distinction over coercing both to empty, explain the compatibility cost and wait on that choice. Continue unrelated quoting checks.

After agreement, integrate once and run the writer-to-importer cases on the combined head. Two isolated green reports cannot prove the round trip. Use Development's existing integrated review, PR gate and retrospective. Record the changed ownership in the existing handoff only if another session needs it.

### Delegate a capability

An Epic requires portable invoices. Ana coordinates the export Feature. She asks Bo to coordinate PBI 82 for CSV output and Kim to coordinate PBI 83 for importing that output. Bo can handle analysis, development and review within the PBI, delegating a short encoding investigation to Lee only if warranted. Lee returns a sample and observed parser behavior to Bo. In refinement, Ana can request independent consumer examples while that investigation runs. She reconciles findings with the domain owner before treating a format choice as settled.

| Relationship | Azure Boards Scrum | GitHub Issues |
| --- | --- | --- |
| Intent and ownership | Epic → Feature 81 → PBIs 82 and 83 | Existing parent issue 81 with sub-issues 82 and 83, linking broader intent where available |
| Evidence needed by 83 | 82 is a Predecessor of 83 | 83 is blocked by 82 where supported |
| Encoding investigation | Child Task if separate ownership needs tracking | Existing checkpoint or authorized sub-issue |

If only one test in 83 needs the sample, gate that test alone and omit the whole-item dependency. Reuse existing links. With comment access alone, leave a proposed relation in an authorized checkpoint and disclose missing native links. With no writes, return the proposed handoff locally. Ana checks the combined consumer example against the Feature and identifies remaining formats. Only the accountable owner accepts the result.

### Resume without a transcript

Use the following input for a fresh session.

> Resume Feature 81. I own acceptance. Arrange existing work and run local checks for 30 minutes. Tracker is read-only. One checkout, no agents. Feature says all formats, 82 says CSV only. Jo reported green tests at b1 yesterday. Jo's heartbeat expired, the draft now points to b2 and the session list is unavailable. 83 consumes 82. The CSV fixture audit is unowned and fixtures are available.

Keep Jo as the last known owner. Inspect available changes and run safe checks serially without disrupting the checkout. Do the unowned audit. Seek a transfer before overlapping work. If another active owner appears, reconcile ownership before writing. Hold dependent integration until the prerequisite is verified on the consuming base. Identify missing format coverage. If the Feature explicitly requires 82 itself to deliver every format, ask the owner to resolve the conflict before expanding 82.

An adequate unpublished checkpoint before checks would read “Jo last owned 82. Activity unknown. Green at b1 reported only. Draft b2 unchecked. 83 waiting on integrated CSV evidence. Current session taking fixture audit only. Confirm transfer and who covers remaining formats.” Replace gaps with actual observations at handoff. No status polling or duplicate comment is needed.

## Comparison and rollout

Two independent agent runs answered the resume fixture, one using adaptive implementation and work item context at `cf099c9`, the other using the initial extracted skill. Both proposed the audit, withheld takeover and dependent work, questioned coverage and respected read-only access. Neither ran product checks. The extracted response also asked whether CSV could complete the Feature. The skill now explicitly preserves the parent criteria and asks which outcomes remain uncovered.

| Measure | Baseline and pilot observations |
| --- | --- |
| Correctness and evidence progress | Both distinguished reported b1 checks from unverified b2. Neither established delivery. |
| Integration rework | Both held 83. No integration was performed, so conflicts avoided and reruns saved are unknown. |
| Human intervention | Each raised one coverage decision and left transfer unresolved. |
| Latency and cost | Both proposed serial work within 30 minutes. No execution timing or spend was measured. |
| Coordination overhead | Neither proposed extra tracker items or workers. The pilot adds a skill lookup when coordination is needed. |

The other fixtures are design checks. Live Azure and GitHub relation handling, installed host discovery, isolated dispatch and takeover remain unvalidated. Before expanding beyond the pilot, compare matched changes for acceptance failures, integration reruns, human decisions, time to verified prerequisites, elapsed time, spend, handoffs and tracker writes. Keep the simpler arrangement unless outcomes improve enough to justify the cost.

Scheduled or event-driven supervision could reduce idle time during long waits. PR shepherding could surface changed heads or failed checks. Both would need host support, scoped authority, fresh evidence, duplicate suppression and stop conditions. Defer them until observed waits justify the overhead. This skill starts no dispatcher, scheduler, lock service, database, automatic merge or backlog work. Use existing retrospectives to evaluate changes.
