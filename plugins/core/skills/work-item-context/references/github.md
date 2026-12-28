# GitHub issues

Use the available authenticated MCP, CLI, or API tool. Resolve host, repository, and issue number explicitly; a bare number needs repository context. Check whether a supplied object is an issue or a PR. A linked PR is an artifact, not automatically the governing work item.

## Read and refresh

For REST, `GET /repos/{owner}/{repo}/issues/{number}` supplies body, state, labels, assignees, and update metadata. Read related PR/spec links and relevant parent/sub-issue context where available. `gh issue view NUMBER --repo OWNER/REPO --json ...` is an alternative when that CLI is installed and authenticated; connectors may provide equivalent reads. Never assume a CLI is mandatory.

Read comments through `/repos/{owner}/{repo}/issues/{number}/comments`. This endpoint returns ascending IDs, accepts `since` for updated comments and page/per-page parameters (up to 100), and does not provide a descending-sort parameter. A first page is not the newest discussion. Use pagination, direct links, and available search to find relevant decisions. A refresh since the last read does not replace the initial decision context. Preserve comment URLs and distinguish edited/superseded proposals from agreement. See [issue operations](https://docs.github.com/en/rest/issues/issues) and [comment operations](https://docs.github.com/en/rest/issues/comments).

Use existing parent and sub-issue links where exposed. Check both blocking and blocked-by relationships for relevant dependencies. A standalone issue needs no parent. Report missing relation access and use verified explicit links where available.

## Workflow mapping

Discover configured labels and available native issue statuses before a transition. [Native statuses](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses) are in public preview and may be unavailable; [planning statuses](https://docs.github.com/en/rest/repos/planning-statuses) can enumerate them. Projects are optional. A tool may expose only open/closed state even when the provider supports more.

Map the team's conventions using native statuses or existing labels. `Todo` is not proof of readiness: assignments or linked PRs can advance status automatically. Status transitions can close or reopen the issue. Closed-as-completed, not-planned, and duplicate are distinct outcomes. If native status is unavailable, use the agreed label mapping rather than inventing or creating labels. A successful response may ignore an unsupported `status` parameter, so read back the actual value.

## Authorized writes

Issue PATCH updates body, state, labels, or other supplied fields; comments are created with POST. Send only authorized changes. Body replacement must preserve unrelated text, and supplying a full labels or assignees array replaces that collection. Prefer label add/remove operations for the specific phase labels when available, preserving unrelated labels. A multi-call phase transition can partially succeed; read the actual result and report the gap rather than assuming atomicity.

GitHub documents [conditional reads, but no general conditional protection for unsafe methods](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api#use-conditional-requests). Do not advertise ETags or `updated_at` as compare-and-swap protection for issue edits. Reread immediately, preserve other participants' content, stop on a detected conflict, and verify afterward. This is best effort; disclose the remaining race. On uncertain comment creation, inspect recent comments for the intended checkpoint before retrying.

Authentication and user authorization are separate. Public reads may need no token; private reads require access. Fine-grained issue reads need Issues read access, and issue mutations need Issues write access subject to the endpoint and repository role. Native status selection requires triage or higher (or an appropriately permitted app); creating labels requires stronger access than applying existing ones. A read-capable connector may lack write tools or native status support. Report that specific limitation and offer proposed text; do not infer missing data from an access failure. See [label permissions](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels).

## Refinement tasks

Use the repository's existing conventions for an investigation issue and link its governing issue in the body. When authorized and supported, attach it as a sub-issue with `POST .../issues/{parent_number}/sub_issues` using the created issue's numeric `id` as `sub_issue_id`. If a separately tracked issue genuinely waits on the finding, the authorized native dependency is `POST .../issues/{waiting_number}/dependencies/blocked_by` with that same numeric `id` as `issue_id`.

Verify the created issue and each requested relation. If a link operation fails or is unavailable, preserve the issue URL, use an authorized checkpoint to express the relationship in text, and report which native relation is missing. [Issue operations](https://docs.github.com/en/rest/issues/issues) · [Sub-issues](https://docs.github.com/en/rest/issues/sub-issues) · [Issue dependencies](https://docs.github.com/en/rest/issues/issue-dependencies)
