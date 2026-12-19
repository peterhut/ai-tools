---
name: work-item-context
description: Load, refresh, and checkpoint shared context for work tied to a GitHub issue or Azure DevOps work item, including resuming a task in a new session and preparing independent reviewer briefs.
---

# Work item context

Keep agreed scope, decisions, evidence, and next actions durable across people and sessions. Use this when the task is tied to a work item; treat background links as supporting material. With no item supplied, preserve the calling workflow's standalone path. This skill supplies context, not an implementation workflow or a lock.

## Resolve and load

1. Use the explicitly supplied item for this task. Otherwise read repository instructions and `docs/agents/issue-tracker.md` to resolve the tracker and item. Explicit configuration takes precedence over Git remote; GitHub code may use Azure Boards. Ask when multiple items could govern the task or the tracker remains ambiguous. An explicit URL is not redirected to a configured default.
2. Discover available authenticated tools and their actual read/write capabilities. Read only the relevant provider guide: [GitHub](references/github.md) or [Azure DevOps](references/azure-devops.md). Missing configuration does not block reading an identified item. For setup or uncertain state mappings, use [configuration](references/configuration.md); for host limitations, use [host compatibility](references/hosts.md).
3. Read current scope and acceptance, ownership, state, and revision/update metadata. Retrieve pertinent parent and linked artifacts, relevant comments and decision records, and any useful handoff. Expand history selectively when the next action needs older evidence or a conflict needs tracing. Follow pagination far enough for the claimed coverage; disclose inaccessible artifacts and partial history. Do not equate an unread decision with no decision.
4. Establish a compact working account: authoritative scope/version, accepted decisions and exceptions, proposals and superseded choices, evidence gaps, current work/verification, and next action. Link sources instead of copying their full history. Separate observation from inference. Reuse an adequate account; ordinary changes need no extra document.

The GitHub body leads scope. Azure Description and Acceptance Criteria jointly lead scope; neither silently overrides the other. The leading description may designate a versioned specification as authoritative detail while retaining outcome, scope summary, and acceptance criteria. Parent Features provide context; conflicting parent requirements require clarification rather than silently expanding the child. Arbitrary comment links do not establish authority.

## Follow relevant relationships

When work spans items, follow only links that affect the next decision. Read upward for intent and constraints, downward for child scope, current coordinator or owner, progress and verified evidence, and sideways for prerequisites and consumers. Distinguish containment from blocking. Check the linked item's current record before relying on a summary. Reconcile conflicting scope with the responsible human and leave unaffected work available.

Reuse existing items. Create a child only for independent ownership, visibility or durable continuity, after checking for duplicates and confirming team visibility. Check authorization separately for creation, linking and assignment. Read back each change. If only some succeed, preserve the item ID, report pending changes and reconcile before retrying only the missing operations. Never recreate a child to repair a failed link. Keep detailed evidence on its governing item and summarize only consequences for the parent. Include current coordination responsibility and any pending transfer in handoffs, separate from transient session or checkout details.

## Interpret decisions and state

Keep comments explicit about their meaning:

- **Proposal:** a suggested choice awaiting agreement.
- **Accepted decision:** an agreed choice, its reason, and who agreed, with a source link when available. Mark scope updates still pending incorporation.
- **Incorporated decision:** an accepted scope change now reflected in the leading description. Choices within existing scope may remain decision records in comments.

Use the project's mapping for **Refinement → Ready for implementation → In progress → Done**, preserving its additional review/testing stages. These are shared concepts, not mandatory provider state names. Normal readiness means the leading description expresses agreed scope, acceptance is verifiable, and no consequential unresolved choice blocks the intended implementation. Establish the delivery boundary during alignment; Done means acceptance and that boundary are met. Cancelled or duplicate work is a different outcome.

When work crosses an agreed phase boundary, reflect it in the tracker if state changes are already authorized; otherwise propose the transition. Establish the project's mapping first and preserve unrelated labels and workflow stages.

State, assignment, authorship, and recency alone do not prove approval. Humans and automations can change state. When state or another account conflicts with scope or evidence, call out the specific conflict and propose a resolution. The human may judge the risk acceptable and direct continuation. Record that choice, its scope, and any stated rationale under existing write authorization. Await the answer for work that depends on the conflict; independent work may continue. Do not automatically revert the state.

A fresh session honors a recorded exception when it clearly covers the current situation. Reconfirm if relevant circumstances changed or its scope is unclear, rather than repeatedly asking about an unchanged accepted exception. An exception is not blanket permission for unrelated departures or tracker writes.

## Synchronize before acting

Before a consequential action—implementing against changed scope, handing off independent work, publishing a scope/state change, or claiming delivery—reread the relevant fields, decisions, and artifact revisions. Compare with the account used to plan the action. Refresh routinely changed facts; surface changed requirements, contradictory decisions, or evidence that invalidates the plan. Recheck the claims the next action relies on, not every historical check or accepted choice.

For writes, use revision-aware protection when the provider and tool support it. If a revision check fails, reread and reconcile rather than retrying stale content. GitHub edits may proceed under existing authorization with a fresh read, preservation of unrelated content, and a post-write read; disclose that this cannot eliminate the read/write race. Stop on detected conflicts and apply the human-resolution rule above. Keep provider guarantees separate from best-effort checks.

## Checkpoint when continuation changes

Record agreed choices affecting scope, behavior, constraints, or significant design when agreed. Checkpoint findings, blockers, milestones, verification, and handoffs when they change how someone should continue. Routine tool use does not warrant a comment.

A compact checkpoint can contain only the applicable parts:

- Decision or finding, rationale, source of agreement, and any scope correction still pending.
- Code/PR/spec links and versions; what was verified on which revision, with remaining gaps.
- Unresolved questions, accepted exceptions, and the next action.

Keep current scope in the leading description and decision history in comments. Link still-relevant records in handoffs so a new session can find them without its predecessor's transcript. Reuse authoritative artifacts; avoid another competing specification.

Tracker writes require explicit, scoped permission. Permission to implement does not imply permission to comment, change scope, state, or ownership. A grant to add comments can cover checkpoints and other records from the calling workflow, such as retrospective findings, on work items in scope. Honor narrower grants and reuse permission for subsequent comments it covers. If read-only or unauthorized, provide proposed text and identify where it remains unpublished. Use an accessible local handoff when useful.

Within a coordinated session, workers return findings to the coordinator for checkpoint publication. Independent sessions may each publish. Assignment establishes neither exclusivity nor decision authority. Before retrying a write with an uncertain outcome, check whether it already succeeded; duplicate comments create misleading history and notifications.

## Track a refinement task

Keep preparation in the governing item's checkpoint by default. Consider a linked work item for a bounded investigation or preparation task when separate assignment or follow-up would help and the people involved can find it through their existing views or queries. Describe the expected result, its intended recipient or assignee when known, and the decision or activity it informs. If visibility is poor, leave the action in the checkpoint.

Follow the relevant provider guide for authorized creation, linking, assignment, or closure. Check for an existing task covering the same work before creating one and reconcile an uncertain write before retrying. In the next authorized checkpoint on the governing item, link the task by title and state what is waiting on its result. Use a native dependency when an entire linked item must wait for the result, the team tracks it that way, and the link is authorized.

Record or link the finding on the task. Before relying on it, check that the expected evidence was supplied and still applies, even when the task is closed. Record human agreement in the governing item's decision history and incorporate scope changes into its leading description under the existing rules. Reassess readiness from the governing item and continue work that can proceed independently.

## Independent reviewer briefs

Give reviewers the agreed requirements/version, acceptance criteria, applicable constraints, relevant accepted decisions, and code. Extract those from mixed comments rather than forwarding the entire discussion. Provide their contents when reviewers lack tracker access and disclose evidence gaps. Keep persuasive implementer rationale, prior review positions, and self-assessment out of the initial brief. After independent findings are recorded, supply that material for reconciliation. A chosen mechanism explicitly required by the agreed scope remains a constraint, even when its rationale is held back.
