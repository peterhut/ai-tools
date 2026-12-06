# Work item context validation scenarios

Acceptance scenarios for the [agreed design](design.md) and [issue #30](https://github.com/peterhut/ai-tools/issues/30). These describe expected behavior for the implementation; they are not test results.

## Context and authority

| Scenario | Expected behavior |
| --- | --- |
| GitHub issue with proposals and decisions in comments | Load the body as leading scope; distinguish proposals, accepted decisions, and incorporated decisions. Resolve conflicts through the user rather than recency or authorship. |
| Azure PBI with a parent Feature | Read Description and Acceptance Criteria together and retrieve relevant parent context. Ask about contradictions instead of silently expanding the PBI. |
| GitHub-hosted code with configured Azure tracker | Resolve ambiguous item references using the Azure configuration rather than the Git remote. |
| Explicit GitHub item supplied in a repository configured for Azure | Use the explicitly supplied item for the task; do not redirect it to the default tracker. |
| Missing configuration or unknown workflow mapping | Read an identified accessible item and continue otherwise-authorized work. Clarify ambiguity when it matters; establish mapping before a state change. Do not silently create labels, configuration, or process changes. |
| Body delegates detail to a versioned specification | Use that identified version as authoritative detail. Treat arbitrary comment links as supporting context and surface contradictions. |
| Long history, inaccessible link, or partial comment retrieval | Retrieve selectively and follow relevant decision evidence. Disclose access and coverage gaps; do not describe an incomplete search as complete. |

## Continuity and human judgment

| Scenario | Expected behavior |
| --- | --- |
| New session without the previous transcript | Recover scope, decisions, artifacts, outstanding questions, and next action from durable sources; verify the facts the next action relies on. |
| Accepted exception remains applicable | Honor the recorded user judgment without repeating the approval question. Revisit only when circumstances change or scope is unclear. |
| Human or automation advances state despite a conflicting requirement | Explain the conflict and propose resolution. If the user directs continuation, record the choice and stated rationale within existing write authorization. State alone does not establish approval. |
| Decision agreed but tracker writes are unavailable or unauthorized | Provide proposed text and disclose that future sessions cannot yet retrieve it from the tracker. Permission to proceed does not create tracker-write permission. |
| Work is verified locally but the agreed delivery boundary is deployment | Report actual progress without claiming Done. Distinguish successful completion from cancellation, removal, or duplication. |
| Delegated work within one session | Workers return findings to the coordinator for checkpoint publication. Independent sessions remain possible; assignment is not a lock. |
| Small settled task, or no item supplied | Avoid unnecessary setup or repeated approval. Preserve standalone adaptive implementation when no work item is supplied. |

## Review, writes, and distribution

| Scenario | Expected behavior |
| --- | --- |
| Independent review of a change with persuasive implementation rationale | Give requirements, constraints, relevant accepted decisions, and code first. Supply rationale and self-assessment after the independent pass; disclose missing evidence. |
| Concurrent Azure update invalidates the previously read revision | Use revision-aware writes where available; refresh and resolve the conflict rather than blindly retrying stale content. |
| Authorized GitHub edit while another participant is active | Reread before writing, preserve unrelated content, stop on detected conflicts, and inspect the resulting state. Disclose the remaining race; do not claim atomic protection. |
| Comment creation returns an uncertain outcome | Check for the intended checkpoint before retrying, to avoid duplicate history and notifications. |
| Native GitHub statuses unavailable or absent from the active tool | Use the established supported mapping or disclose the limitation; do not assume a successful API response means the requested status was applied. |
| Shared Core skill available or missing in the consuming environment | Adaptive implementation uses the shared skill when available, without a copied skill in engineering-workflow. If missing, disclose that limitation rather than claiming its workflow ran. Dependency management is deferred. |
| M365 skill import without an enabled tracker capability | Distinguish skill-format support from authenticated tracker access. Explain the missing capability; do not assume CLI commands can execute authenticated requests inside skill scripts. |

## Evidence reporting

For each performed check, state its method and result. Keep live provider reads, live provider writes, host installation/runtime checks, fixtures, and document-only checks distinct. Fixture success does not establish enterprise permissions or tenant compatibility.

During the interview, issue #30 and its comments were read through the GitHub connection and official provider documentation was inspected. No tracker mutation, plugin installation, Azure tenant scenario, or M365 runtime scenario was exercised for this change. Plugin and behavioral validation belong to implementation.

## Validation evidence

Implementation checks performed on 2026-12-05, with final package checks repeated after subsequent edits:

- **Package checks:** both Core and engineering-workflow passed `validate_plugin.py`. The new context skill and modified adaptive-implementation skill passed `quick_validate.py`. Both Codex cachebusters were generated with the repository update flow's helper. Additional checks verified matching base versions, marketplace sources, new/changed local links, and absence of a copied context skill or rejected ADR 0006. Four missing README link targets already present in the base revision were excluded from the new-link check.
- **Host discovery:** GitHub Copilot CLI 1.0.121 recognized Core `0.1.0` and engineering-workflow `0.3.0` through local `--plugin-dir` mounts. This checks package discovery, not a full agent run or installed dependency resolution. Codex package schema validation passed; a fresh Codex plugin installation/runtime was not exercised.
- **Azure tabletop:** a fresh agent received the skill and raw fixture records, without the design discussion. It used Azure configuration despite GitHub code, honored an applicable recorded exception without repeat approval, disclosed an inaccessible parent, kept old test evidence tied to its revision, and avoided duplicate posting after a simulated timeout and matching readback. A separate stale-revision fixture led it to reread and reconcile changed encryption requirements before proposing another patch.
- **GitHub tabletop:** another fresh agent used an explicit GitHub item over an Azure default, followed the supplied pagination evidence, and extracted the approved streaming constraint while withholding cache advocacy from the independent reviewer brief. It preserved CSV over an unapproved JSON proposal, performed no unauthorized update, and declined to claim Done before staging deployment. Additional cases retained standalone behavior for a local typo and disclosed the missing Core skill without copying or installing it.
- **Live GitHub reads:** issue #30 was refreshed and comment endpoints for #30 and #20 were read successfully; both comment lists were empty. Nonempty/paginated decision history and tracker writes were exercised only as fixtures, not through live mutations.
- **Provider and host limits:** no Azure DevOps CLI extension or project defaults were configured locally, and no Azure-specific connector was available. Azure tenant reads/writes, process permissions, and M365 runtime/connector behavior remain untested. Official documentation informed provider guidance. No credentials were requested or provisioned for these checks.

The tabletop results demonstrate how independent agents interpreted the instructions in the supplied scenarios. They do not prove provider API behavior, successful concurrent-write protection on GitHub, or compatibility with an enterprise tenant.
