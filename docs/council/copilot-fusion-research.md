# Copilot Fusion and council

Research date: 2026-10-28. Repository baseline: `2237618ff977276762ce8b6ab26190fc8e0d0bc8`.

## Recommendation

**Use Fusion to reduce model-selection work, or offer a separately named Fusion-assisted assessment. Do not treat one Fusion request as an equivalent implementation of the current council skill.** Council requires identifiable reviewers, preserved private positions, directed exchanges, and fidelity checks. Fusion provides runtime-managed routing and critique, without a documented interface for those council controls. This is a design inference from the repository contract and the interfaces investigated below, not a finding that Fusion produces worse assessments.

If the objective is to eliminate both subagents and custom model selection, a single Fusion assessment is the practical documented option, with an explicit reduction in process guarantees. If council's existing guarantees are required, retain separate review contexts and moderator-managed records. External independent Copilot sessions could replace *host subagent dispatch*, but would still be separate agents coordinated by an outer controller; Fusion alone would not replace that controller.

This investigation changes no plugin behavior and creates no release or PR. The findings were gathered by a background research agent and checked in the parent thread.

## Scope and source confidence

Read these at the baseline above:

- [AGENTS.md](https://github.com/peterhut/ai-tools/blob/2237618ff977276762ce8b6ab26190fc8e0d0bc8/AGENTS.md)
- [council](https://github.com/peterhut/ai-tools/blob/2237618ff977276762ce8b6ab26190fc8e0d0bc8/plugins/architecture/skills/council/SKILL.md)
- [host execution](https://github.com/peterhut/ai-tools/blob/2237618ff977276762ce8b6ab26190fc8e0d0bc8/plugins/architecture/skills/council/references/hosts.md)
- [deliberation](https://github.com/peterhut/ai-tools/blob/2237618ff977276762ce8b6ab26190fc8e0d0bc8/plugins/architecture/skills/council/references/deliberation.md)
- [sources](https://github.com/peterhut/ai-tools/blob/2237618ff977276762ce8b6ab26190fc8e0d0bc8/plugins/architecture/skills/council/references/sources.md)
- [glossary](https://github.com/peterhut/ai-tools/blob/2237618ff977276762ce8b6ab26190fc8e0d0bc8/docs/council/GLOSSARY.md)

These are the primary sources for the local requirements, not claims about GitHub's product.

All external evidence below is GitHub documentation, GitHub-authored research communication, or GitHub SDK source. The supplied Fusion URL succeeded with `curl`; its rendered text was checked against the official docs repository. Documentation was inspected at [`github/docs@57f571f`](https://github.com/github/docs/tree/57f571f065a75c31071127b8027a44b064181add); SDK source at [`github/copilot-sdk@e22b95e`](https://github.com/github/copilot-sdk/tree/e22b95e6ead5e1de7e9a68d3087b8d28dc5f364a). Pinned links below preserve important implementation details; product documentation links give the readable current pages.

**Verification limit:** `/usr/bin/copilot` exists as a launcher, but both `copilot --version` and `copilot --help` returned: “GitHub Copilot CLI was not found.” No installation, authenticated request, model invocation, billing experiment, or ACP handshake was attempted. Account entitlement, deployed runtime compatibility, event delivery, and actual council quality remain untested.

## Availability and the three different mechanisms

**Current Fusion availability.** GitHub documents general availability in VS Code, Copilot CLI, the Copilot app, and JetBrains. Standard is available across plans and selects one model; High and Max can add model calls and require Pro+, Max, Business, or Enterprise. Fast is an unselectable VS Code inline-chat tier. Policies and entitlement can remove Fusion from the picker. Its model pool and patterns can change. [Fusion documentation][fusion]

The CLI's model-selection guide documents interactive `/model` and non-interactive `--model fusion --fusion-tier standard|high|max`. Fusion effort is a routing/orchestration preference; it must not be confused with a model's separate `--effort` / `--reasoning-effort` setting. [CLI model selection][cli-model], [CLI command reference][cli-reference]

**Auto selects a model.** GitHub's current Auto documentation describes task-sensitive routing and says surfaces offering Fusion display it in place of Auto. Auto's Efficiency, Balance, and Intelligence preferences bias routing; they do not establish several named reviewers. Therefore an SDK field named `autoTier` must be interpreted using runtime metadata, rather than assuming every such setting has identical product behavior. [Auto model selection][auto], [SDK routing descriptors][sdk-routing]

**Fusion selects an execution pattern.** GitHub's research explanation distinguishes a direct single-model attempt, a cascade with a judging/escalation gate, and a draft–critique–revision workflow. These are internal inference workflows rather than a user-authored meeting procedure. That September explanation described one critic and one revision; current docs describe parallel critics. The historical description is not a current guarantee about critic count or families. [GitHub's HydraFusion research announcement][research-blog], [current critique description][fusion]

**Fleet delegates agent work.** `/fleet` asks the main agent to divide work among subagents, each with its own context. It can use named custom agents, but the orchestrator determines decomposition and dependencies. The flag `--fleet` supports `-p`, `-i`, and piped prompts; it is explicitly incompatible with `--acp`. Fleet is thus an existing agent-orchestration mechanism, not a way of avoiding subagents. [Agent delegation concepts][delegation], [CLI fleet guide][fleet-cli]

**Inference:** model routing and task delegation are different layers. Choosing Fusion should not be assumed to disable a skill's instructions to dispatch agents. Fusion itself does not start subagents. A `/council` invocation still loads the current requirement to run genuine separate reviewers. Simply changing the session's model picker cannot make the existing skill a Fusion-only workflow. [Fusion limitations][fusion], [local execution contract](https://github.com/peterhut/ai-tools/blob/2237618ff977276762ce8b6ab26190fc8e0d0bc8/plugins/architecture/skills/council/references/hosts.md)

## What can be controlled programmatically?

### CLI: documented Fusion entry point

The following is an **unexecuted illustrative assessment**, not an invocation satisfying council. It assumes the caller has already supplied a readable frozen snapshot and brief at the example path:

```bash
copilot --model fusion --fusion-tier high \
  --available-tools=view --allow-tool=view \
  --no-ask-user --output-format=json \
  -p 'Read /path/to/frozen-snapshot/assessment-brief.md and its evidence files.
Assess the implemented design against its quality drivers and alternatives.
Report evidence, assumptions, tradeoffs, coverage, and unresolved premises.
Do not invoke council or other review skills, dispatch agents, or change files.'
```

The Fusion command spelling is documented. Tool filtering, permissions, disabling questions, and JSONL output are documented CLI facilities. The prompt and restriction to `view` are proposed choices for this read-only assessment. They also limit what facts the solver can investigate: additional tooling would need an intentionally scoped permission policy. No recommendation to grant blanket shell or write permission is implied. [CLI model selection][cli-model], [programmatic reference][programmatic], [programmatic guide][programmatic-guide]

Fusion's product UI shows progress and model identities, but only the final response, holding intermediate drafts. JSON output and `--share=PATH` offer capture/export mechanisms, but the programmatic reference does not promise that either exposes every Fusion critic record. Output format alone is not proof of an auditable council transcript. [Fusion presentation][fusion], [programmatic reference][programmatic]

### SDK: real experimental observability, incomplete council control

The SDK source establishes more than “Fusion only has a UI”:

- `SessionConfigBase.model` accepts a model ID; the client forwards it to session creation. `session.setModel()` switches a session's selection. This supports investigating a Fusion-backed session, but is not a tested end-to-end Fusion integration here. [SDK types][sdk-types], [SDK client][sdk-client], [SDK session][sdk-session]
- Generated model-list responses include Auto routing metadata. `AutoTierDescriptor` carries an opaque ID, execution `type` supporting Fusion modes, optional `fusionTier`, and availability status. `setModel("auto", { autoTier: ... })` and `setAutoTier(...)` exist; a pending change is not a committed selection. **Inference:** an adapter should discover enabled descriptors, preserve their opaque IDs, and verify the committed state. Do not invent SDK IDs from display labels or assume the CLI's tier strings are SDK preferences. [SDK routing descriptors][sdk-routing], [SDK session][sdk-session]
- `session.fusion_resolved` records the chosen pattern, models, and optional critic phase identities; its critic list explicitly permits repeated model IDs. `assistant.fusion_phase_completed` includes textual `content`, `verdict`, model, phase ID, scope, status, effort when supplied, and usage. `session.fusion_completed` includes aggregate usage, outcome, final-source phase/model, and degradation information. **These schemas provide an experimental basis for capturing actual critic feedback**, beyond the final-response UI. [SDK Fusion event contracts][sdk-events]

All these Fusion event contracts and generated routing surfaces are experimental. Some replay/projection fields are additionally internal. Schema presence proves the surface exists at the inspected source revision; it does not prove that every shipping runtime emits every optional field or that every client forwards it. An adapter must pin compatible versions and validate real event capture before relying on it. [SDK Fusion event contracts][sdk-events], [SDK routing descriptors][sdk-routing]

No public council-like control was found in the inspected session configuration, model RPCs, or Fusion event contracts: no force-critique option, requested critic count, per-critic perspective/prompt, user-chosen Fusion roster, or command to resume a particular internal critic with an objection. This is a bounded negative finding about those inspected interfaces, not a claim about GitHub's private implementation. [SDK types][sdk-types], [SDK routing descriptors][sdk-routing], [SDK session][sdk-session]

### ACP: transport support is not verified Fusion support

Copilot's ACP server is documented in public preview, using stdio or TCP. The documented `session/new` parameters do not carry reasoning or tool-filter settings; server startup flags supply those initial settings. ACP advertises supported slash commands through `available_commands_update`, including invocable skills. Unadvertised command text can be forwarded to the model instead of executed as a command. [ACP reference][acp]

The examined ACP documentation does not specify Fusion-tier negotiation or forwarding of Fusion's SDK phase records. Consequently, **Fusion through an ACP host is unverified**, rather than established as either supported or impossible. Check the actual client/server model configuration and event translation before making an integration claim. The explicit `--fleet`/`--acp` incompatibility establishes only that flag combination's limitation; it says nothing conclusive about all internal delegation capabilities. [ACP reference][acp], [CLI fleet guide][fleet-cli]

BYOK support in ACP also does not establish that an arbitrary provider or OpenAI-compatible endpoint implements Copilot Fusion. Do not equate using the Copilot transport with having GitHub's routing service and eligible model pool. This is an integration inference; no generic Fusion API endpoint was verified. [ACP reference][acp], [SDK routing descriptors][sdk-routing]

## Fit against council's actual requirements

The following conclusions compare the local skill and deliberation contract with the documented interfaces; they are design inferences.

**Private preparation:** council assigns perspectives before independent investigation and preserves every initial position before revealing peers' conclusions. Fusion's critique evaluates a common draft. SDK event records distinguish isolated review scope, but that is not evidence of three blank-slate architectural assessments. It would be inaccurate to fabricate initial reviewer positions from the final response. [Local council](https://github.com/peterhut/ai-tools/blob/2237618ff977276762ce8b6ab26190fc8e0d0bc8/plugins/architecture/skills/council/SKILL.md), [SDK phase scopes and outputs][sdk-events]

**Model diversity:** council prefers different families but permits a disclosed same-model fallback. Fusion's repeated critic model IDs show that multiple critic phases need not imply family diversity. The important mismatch is the missing ability to guarantee and record the required reviewer preparation, not merely losing custom model choice. [Local host contract](https://github.com/peterhut/ai-tools/blob/2237618ff977276762ce8b6ab26190fc8e0d0bc8/plugins/architecture/skills/council/references/hosts.md), [SDK critic identities][sdk-events]

**Directed multi-round feedback:** council routes a concrete objection to a respondent, returns the answer to its objector, preserves reasons for revisions, and continues while useful progress is possible. Fusion's follow-up metadata can recommend reusing a primary model or rerouting. Another prompt is another runtime-managed turn, not documented access to the previous critic as the same logical reviewer. Captured critic text could inform a later prompt, but that would require an outer controller and would not itself establish critic continuity. [Local exchange contract](https://github.com/peterhut/ai-tools/blob/2237618ff977276762ce8b6ab26190fc8e0d0bc8/plugins/architecture/skills/council/references/deliberation.md), [SDK follow-up contracts][sdk-events]

**Dissent and fidelity:** council requires a reviewer to check the account and each retained dissenter to check its portrayal. No investigated Fusion interface offers that targeted callback. Asking the final model to list disagreements is useful reporting guidance, but does not prove it preserved actual dissent or obtained an originator's fidelity check. [Local fidelity requirements](https://github.com/peterhut/ai-tools/blob/2237618ff977276762ce8b6ab26190fc8e0d0bc8/plugins/architecture/skills/council/references/deliberation.md)

**Independent evidence access:** an internal isolated critic is not automatically an agent that inspected the repository. The September research announcement described tool-less review contexts. Current schemas expose phase records but do not prove that every critic independently investigated the full snapshot. Record actual coverage and supplied evidence instead of borrowing the solver's coverage for every critic. [Research announcement][research-blog], [SDK phase records][sdk-events]

## Model control, costs, and constraints

**Control exists at several levels.** An individual chooses the Fusion tier; that is not a per-reviewer model assignment. Enterprise administrators can configure the models available to Fusion, intersected with other policies. Thus “Fusion offers no model control at all” would be wrong, while promising an exact three-family roster would also be unsupported. [CLI model selection][cli-model], [enterprise Fusion model configuration][policy]

For explicit models, Copilot custom agents retain a different contract: model and reasoning settings can be set per agent, and `model-policy: required` / SDK `modelPolicy: "required"` avoids treating the selected model as merely preferred. The SDK otherwise documents fallback to the parent model. This is a reason to keep explicit dispatch when the caller requests particular reviewers or settings. [CLI custom agents][custom-cli], [SDK custom-agent configuration][sdk-types]

**Billing is aggregate token usage, not a flat council price.** Fusion has no separate surcharge; constituent calls are charged at their model rates. Paid plans have a documented 30% Fusion discount through November 30, 2026. Do not project that promotion beyond its stated end. [Fusion billing][fusion], [pinned promotion text][promotion]

Pricing depends on input, output, cache reads, and applicable cache writes; AI credits represent usage, with one credit equal to $0.01. Auto's separate 10% paid-plan discount should not be assumed to stack with Fusion's promotion. Existing annual plans on legacy request billing are a separate case, and their documentation warns that new models/features are unavailable. Confirm the actual account's entitlement and billing regime rather than deriving access from the subscription name alone. [Model pricing][pricing], [individual billing][billing], [Auto documentation][auto], [legacy billing constraints][legacy]

**Cost prediction is limited.** Record the actual route, calls, elapsed time, and aggregate usage. SDK usage events and metrics provide per-call and accumulated data; `assistant.usage.cost` is a premium-request multiplier, not a dollar amount. Fusion completion data additionally exposes phase totals and `totalNanoAiu`; preserve the unit and verify conversion before displaying money. [Usage and billing metrics][usage], [SDK Fusion accounting][sdk-events]

**Budgets are soft.** CLI `--max-ai-credits` is documented for non-interactive tasks, with a minimum of 30 credits; an in-flight response can exceed the limit. The SDK's `sessionLimits.maxAiCredits` is also checked after model calls. Neither promises a hard council-wide ceiling across several sessions. An outer moderator would still need to reserve readout capacity and account for every session/round. [CLI limits][cli-limits], [SDK session limits][sdk-limits]

**Read-only and context limits remain material.** Discarding a Fusion draft does not automatically undo workspace edits. Each phase remains bounded by its executing model's context window. Frozen evidence and enforced tool permissions still matter, especially when an assessment must preserve dirty source work. [Fusion limitations and context behavior][fusion], [programmatic permission guidance][programmatic-guide]

**No demonstrated council advantage:** GitHub's published benchmark results concern controlled coding workflows, evaluated model pools, and estimated costs. They do not compare this repository's ATAM-inspired council against Fusion, or measure dissent fidelity and architecture tradeoff coverage. There is no primary-source basis here to promise equivalent review quality or a particular percentage saving for council. [Research evaluation and qualifications][research-blog]

## Practical options and decision conditions

1. **Keep council and simplify its roster.** With an explicit caller override or a disclosed capability fallback, use genuinely separate reviewers with inherited/default models where supported. This follows the local override/fallback policy and removes custom family selection without losing the protocol. Fusion could be considered for the moderator or independent outer sessions only after host-specific capability verification; do not assume subagents inherit Fusion orchestration.
2. **Offer a separate Fusion-assisted assessment.** Use the same quality drivers, snapshot, scenarios, alternatives, and evidence discipline in one request. Label absent reviewer guarantees and unperformed fidelity checks. A lighter name and contract would avoid implying the existing council ran. High/Max are reasonable pilot candidates where entitled, not a guarantee that critique will occur.
3. **Explore an SDK-backed workflow only if auditability justifies it.** Capture experimental phase records and real usage; use separate outer review contexts for preparation and directed exchanges. This could simplify model routing while retaining council, but is an orchestration implementation project, not a replacement achieved by changing a skill prompt.

Before adopting any option, test a fixed set of immutable changes, including proportionate changes with no material concern. Compare a strong single assessment, Fusion-assisted assessment, and current council using human assessment of supported considerations, missed tradeoffs, false objections, dissent fidelity, time, and actual spend. Record execution patterns and failures rather than assuming every Fusion run exercised critique. These are proposed evaluation conditions, consistent with [council's existing evaluation guidance](https://github.com/peterhut/ai-tools/blob/2237618ff977276762ce8b6ab26190fc8e0d0bc8/plugins/architecture/skills/council/references/sources.md#evaluate-the-adaptation), not product claims.

**Decision:** Fusion is a credible optional routing and assessment backend. Its documented controls and experimental records do not currently justify replacing council's separate reviewers and deliberation protocol with one Fusion call while keeping the same promises.

[fusion]: https://docs.github.com/en/copilot/concepts/models/copilot-fusion
[cli-model]: https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/choose-a-model
[cli-reference]: https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference
[auto]: https://docs.github.com/en/copilot/concepts/models/auto-model-selection
[research-blog]: https://github.blog/ai-and-ml/github-copilot/project-hydrafusion-frontier-quality-via-multi-model-orchestration/
[delegation]: https://docs.github.com/en/copilot/concepts/agent-capabilities/choosing-and-delegating-agent-work/delegating-and-parallelizing-work-with-agents
[fleet-cli]: https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion
[programmatic]: https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-programmatic-reference
[programmatic-guide]: https://docs.github.com/en/copilot/how-tos/copilot-cli/automate-copilot-cli/run-cli-programmatically
[acp]: https://docs.github.com/en/copilot/reference/copilot-cli-reference/acp-server
[policy]: https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-availability-of-default-models#configuring-models-available-for-copilot-fusion
[custom-cli]: https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli#delegating-focused-tasks-to-a-specific-model
[pricing]: https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing
[billing]: https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing
[legacy]: https://docs.github.com/en/copilot/reference/copilot-billing/request-based-billing-legacy/model-multipliers-for-annual-plans
[promotion]: https://github.com/github/docs/blob/57f571f065a75c31071127b8027a44b064181add/data/reusables/copilot/fusion-promotional-discount.md
[usage]: https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/usage-and-billing
[cli-limits]: https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/set-session-limit
[sdk-limits]: https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/session-limits
[sdk-routing]: https://github.com/github/copilot-sdk/blob/e22b95e6ead5e1de7e9a68d3087b8d28dc5f364a/nodejs/src/generated/rpc.ts#L9279
[sdk-events]: https://github.com/github/copilot-sdk/blob/e22b95e6ead5e1de7e9a68d3087b8d28dc5f364a/nodejs/src/generated/session-events.ts#L4949
[sdk-types]: https://github.com/github/copilot-sdk/blob/e22b95e6ead5e1de7e9a68d3087b8d28dc5f364a/nodejs/src/types.ts
[sdk-client]: https://github.com/github/copilot-sdk/blob/e22b95e6ead5e1de7e9a68d3087b8d28dc5f364a/nodejs/src/client.ts#L1835
[sdk-session]: https://github.com/github/copilot-sdk/blob/e22b95e6ead5e1de7e9a68d3087b8d28dc5f364a/nodejs/src/session.ts#L2790
