# Azure DevOps Boards

Resolve the organization URL, project, work item ID, and work item type. Azure Boards can govern code hosted elsewhere. Use an already available authenticated MCP/API capability or the Azure DevOps CLI extension; discover actual tool support rather than requiring a runtime, extension installation, or custom fields.

## Read and refresh

REST `GET https://dev.azure.com/{organization}/{project}/_apis/wit/workitems/{id}?$expand=relations&api-version=7.1` exposes fields, revision (`rev`), and relations. Read `System.Title`, `System.Description`, `Microsoft.VSTS.Common.AcceptanceCriteria` when present, `System.State`, `System.AssignedTo`, and relevant relations. Follow relevant parent relations and pertinent artifact/spec links; disclose inaccessible parents. Field availability depends on the process and work item type. If a field is absent, establish the project's actual scope/acceptance location rather than creating a custom field. See [work item reads](https://learn.microsoft.com/en-us/rest/api/azure/devops/wit/work-items/get-work-item?view=azure-devops-rest-7.1).

Comments are separate: `GET .../_apis/wit/workItems/{id}/comments?api-version=7.1-preview.4` supports `$top`, `continuationToken`, and `order`. Follow continuation tokens when relevant history needs more pages. There is no documented `since` filter on this endpoint; use ordering and comment IDs/versions to locate relevant changes. Retain decision provenance and account for edits/deletions when evidence is inconsistent. See [comment reads](https://learn.microsoft.com/en-us/rest/api/azure/devops/wit/comments/get-comments?view=azure-devops-rest-7.1).

For Scrum, follow the actual hierarchy in either direction as needed. An Epic frames strategic outcomes and dependencies, a Feature integrates consumer capability across PBIs, a PBI or Bug can span analysis, development and review, and a Task can bound execution. Respect local Bug placement. Check Predecessor and Successor links separately. Any level can delegate further when useful.

## Workflow mapping

Read the configured mapping and actual process states. Scrum PBIs commonly use New, Approved, Committed, Done, and Removed; Agile User Stories and Basic Issues use different names. Approved supports planning; Committed means sprint commitment, not proof that coding has started. Azure's state categories can also distinguish implemented-but-unverified work from completion. Preserve the team's review/testing stages and transition rules. See [process workflows](https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/choose-process?view=azure-devops) and [state categories](https://learn.microsoft.com/en-us/azure/devops/boards/work-items/workflow-and-state-categories?view=azure-devops).

Map shared phases to existing fields, states, and conventions; if no state distinguishes readiness, discuss the project's mapping rather than changing the process. State is evidence to reconcile with requirements and decisions, not independent authority.

## Authorized writes

Use `PATCH .../_apis/wit/workitems/{id}?api-version=7.1` with `application/json-patch+json`. Begin the patch with a test of the revision just read, followed only by authorized field changes. For example, with the actual prior revision substituted:

```json
[
  {"op": "test", "path": "/rev", "value": 42},
  {"op": "add", "path": "/fields/System.Description", "value": "The reconciled description"}
]
```

Preserve unrelated description/acceptance content and HTML formatting. A failed revision test requires a fresh read and reconciliation. `validateOnly` can check the proposed patch without saving; ordinary updates must respect process rules. Do not bypass rules to force a transition. See [work item updates](https://learn.microsoft.com/en-us/rest/api/azure/devops/wit/work-items/update?view=azure-devops-rest-7.1).

Post checkpoints using `POST .../_apis/wit/workItems/{id}/comments?format=markdown&api-version=7.1-preview.4` with a `text` body. Comments and field patches are separate operations, not one transaction. If one succeeds and the other fails, report what is durable and what remains pending. Check for an already-created comment after an uncertain response before retrying. See [comment creation](https://learn.microsoft.com/en-us/rest/api/azure/devops/wit/comments/add-work-item-comment?view=azure-devops-rest-7.1).

The REST documentation identifies `vso.work` for reads and `vso.work_write` for writes. Effective access also depends on project/area permissions, identity, and process rules; credentials with a scope do not themselves authorize the user-requested action. Use the host's supported authentication flow. If the available tool cannot express revision protection, prefer another available authenticated operation that can; otherwise disclose the lost protection before a best-effort write under the shared skill's rules. Report read-only access and provide proposed field/comment text when writes are unavailable.

## Child creation

Resolve the permitted child type and required fields from the actual process, including Bug placement. Verify the parent relation and team visibility through the intended area, iteration and board or query. An Epic may need a Feature and a Feature may need a PBI. Use the Task example below only for a confirmed Task. If the mapping is unclear, propose the child and keep working with existing links.

## Refinement tasks

Use a child Task of the PBI or its equivalent where the project supports it. The REST create operation is `POST .../_apis/wit/workitems/$Task?api-version=7.1` with `application/json-patch+json`. A patch that supports creation with relations can add `System.LinkTypes.Hierarchy-Reverse` to `/relations/-` on the Task with the governing work item's REST URL. Read back the relation. For a separately tracked item that truly waits on the Task, Azure's distinct dependency is a Predecessor link from the waiting item to the Task. If a requested relation is unavailable, record the relationship in an authorized checkpoint and report the gap. [Work item creation](https://learn.microsoft.com/en-us/rest/api/azure/devops/wit/work-items/create?view=azure-devops-rest-7.1) · [Link types](https://learn.microsoft.com/en-us/azure/devops/boards/queries/link-type-reference?view=azure-devops)

The product Board's checklist is visible from the PBI card. The sprint Taskboard depends on team and iteration filters. For a PBI outside those views, check whether the assignee uses **Assigned to me** or the team already uses a suitable query. Use the team's existing area and iteration conventions. [Board checklists](https://learn.microsoft.com/en-us/azure/devops/boards/boards/add-task-checklists?view=azure-devops) · [Sprint filtering](https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/best-practices-product-backlog?view=azure-devops) · [Assigned work](https://learn.microsoft.com/en-us/azure/devops/boards/work-items/view-add-work-items)
