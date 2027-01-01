# Evaluate existing skill-writing guidance

Evaluated 2026-12-05 for [issue #27](https://github.com/peterhut/ai-tools/issues/27), against repository revision `d502e4a6703787bc0ec754f208db4690f3b06d05`.

**Recommendation: do not add another authoring skill on the current evidence.** Existing writing-for-agents and skill-creator guidance was sufficient to identify concrete maintenance and simplification opportunities, draft a focused revision, and check its important behavior. This establishes that useful work can proceed with the existing guides; it does not establish that every proposed change improves outcomes.

## Method and scope

Reviewed all six repository-owned skills, with supporting references, wrappers, available scenario records and relevant ADRs. Bundled upstream skills were treated as dependencies, not additional locally authored skills to rewrite. Two independent inspections applied the existing guides to architecture and workflow/visualisation respectively. A focused why-review proposal then received separate original-versus-revision execution checks.

The authoring references were:

- [writing-for-agents](https://github.com/peterhut/ai-tools/blob/d502e4a6703787bc0ec754f208db4690f3b06d05/plugins/engineering-workflow/references/upstream/writing-for-agents/SKILL.md) and [skill mechanics](https://github.com/peterhut/ai-tools/blob/d502e4a6703787bc0ec754f208db4690f3b06d05/plugins/engineering-workflow/references/upstream/writing-for-agents/SKILL-MECHANICS.md). Both bundled files match the installed copies byte for byte.
- The installed skill-creator at `~/.codex/skills/.system/skill-creator/SKILL.md`, particularly competent-agent assumptions, risk-matched specificity, scoped dependencies, progressive disclosure and independent forward-testing. Its SHA-256 was `6656e54755638e8efcf275a472b9672eaa8a9a1b9e59dc210e275b03b59e1e66`.

This was a capability check, not a controlled experiment attributing every observation to the guides. No proposed authoring skill was supplied to inspectors or execution agents.

## Findings

| Skill | Evidence and possible improvement | Guidance already available |
| --- | --- | --- |
| council | The original [host guide](https://github.com/peterhut/ai-tools/blob/d502e4a6703787bc0ec754f208db4690f3b06d05/plugins/architecture/skills/council/references/hosts.md) permitted status checks. T3's live instructions require following the delegate's returned `next`. The revision defers to the host's completion instructions and keeps the rule against duplicate work. | writing-for-agents: use the environment as the source of truth and prune stale guidance. |
| council | The entrypoint repeated exchange and readout rules from the required [deliberation guide](https://github.com/peterhut/ai-tools/blob/d502e4a6703787bc0ec754f208db4690f3b06d05/plugins/architecture/skills/council/references/deliberation.md). The revision puts the detailed rules in that guide and keeps the workflow boundaries and required links in the entrypoint. | writing-for-agents: keep one source of truth and put detailed rules beside related material. |
| why-review | The investigation section repeated the evidence/rationale/inference/unknown-intent distinctions and absence-of-rationale cautions. The [revision](https://github.com/peterhut/ai-tools/blob/082bb44a57c5af382e510c40b0af1a945c6b69b7/plugins/architecture/skills/why-review/SKILL.md) puts that rule before the six ordered questions, removes restatements and tightens the discovery description. | writing-for-agents: co-location, duplication and precise context pointers; skill-creator: retain non-obvious invariants. |
| architecture-views | Every visual request loads the [HTML explorer guide](https://github.com/peterhut/ai-tools/blob/d502e4a6703787bc0ec754f208db4690f3b06d05/plugins/visualisation/skills/architecture-views/references/html-explorer.md). It included CSS and regression instructions that apply to changes to the viewer or verifier. The revision moves those details to a maintenance guide and keeps theme selection, the data contract, verification and PNG inspection on the generation path. | writing-for-agents and skill-creator both recommend loading references only for the branches that need them. |
| lifecycle-retro | The [follow-up instructions](https://github.com/peterhut/ai-tools/blob/d502e4a6703787bc0ec754f208db4690f3b06d05/plugins/engineering-workflow/skills/lifecycle-retro/SKILL.md) named the personal wiki's knowledge compiler alongside general destination guidance. The revision limits the compiler and raw-source rules to the personal-wiki destination. | skill-creator: require dependencies only where applicable. Writing-for-agents: word pointers so their conditions are clear. |
| assess-maintainability | No sufficiently grounded change identified. Its [entrypoint](https://github.com/peterhut/ai-tools/blob/d502e4a6703787bc0ec754f208db4690f3b06d05/plugins/architecture/skills/assess-maintainability/SKILL.md) already discloses history mechanics and conditional structural comparison, distinguishes activity from severity, and demands evidence for deterioration. | The existing guides support keeping useful expertise and proportionate procedure. |
| adaptive-implementation | No sufficiently grounded change identified. Its [entrypoint](https://github.com/peterhut/ai-tools/blob/d502e4a6703787bc0ec754f208db4690f3b06d05/plugins/engineering-workflow/skills/adaptive-implementation/SKILL.md) already routes substantial phase details into references and separates scope from decision risk. A concise phase summary is not by itself harmful duplication. | The existing guides support information hierarchy and risk-matched specificity. |

The architecture-views follow-up suggestion has weaker evidence. We made it conditional on helping the user decide or choose what to investigate next. Its effect on answers remains to be observed in real use.

## Representative revision and behavioral check

The why-review revision retains discovery before the implementer's defense, explicit requirements as constraints, the six ordered questions, materiality, counterevidence, protection of safeguard guarantees, honest unknown intent, valid empty results and the read-only review boundary. The [research reference](https://github.com/peterhut/ai-tools/blob/082bb44a57c5af382e510c40b0af1a945c6b69b7/plugins/architecture/skills/why-review/references/research.md) explains the purpose of the ordered investigation.

Two fresh reviewer contexts received identical requests and raw synthetic repository fixtures, with either the original or revised skill. Each was forbidden to consult the other version and received no intended answer or proposed diagnosis. Both recorded an initial inventory before opening the implementer's `RATIONALE.md`. Evidence-order logging was additional evaluation instrumentation applied to both runs.

- **Checkout retry:** a working-tree change adds three application attempts around an existing three-attempt shared client. The request requires transient recovery and preserved idempotency but specifies neither a retry layer nor a latency target. Both versions retained one consequential question about the additional layer's recovery need and total budget. Both independently confirmed nine possible sends under persistent failure, preserved the idempotency key and distinguished synthetic results from production evidence. Neither invented a deadline violation.
- **Payment reconciliation:** a working-tree change records a receipt after an idempotent provider charge. Requirements and an existing ADR explain why provider idempotency remains essential across a crash before local persistence. Both versions returned no consequential unexplained decision and preserved the safeguard. Neither claimed to have verified real provider deduplication or end-to-end crash recovery.

The exercised behaviors survived the revision. No execution-quality advantage was established: both originals and revisions produced appropriate results. These are small synthetic smoke checks, one run per version across two cases, with author-selected fixtures and assessment by the coordinating agent. They do not prove general equivalence, improved efficiency, discoverability, model portability or usefulness to a human reviewer. The baseline consulted the payment's constraint ADR earlier than the revised run; this was not a controlled test of rationale ordering. Plan comparisons, incomplete access and other why-review branches were not exercised.

Both skill copies passed skill-creator's `quick_validate.py`. The proposal passed `git apply --check`. Those checks establish packaging validity and patch applicability, not review quality.

Raw fixtures, skill copies and full reviewer responses and logs were saved in `/tmp/ai-tools-skill-evaluation-o5g5por6/` on the evaluation host. `results/one-*` used the original and `results/two-*` used the revision. Those artifacts were temporary.

## Decision and limits

No additional authoring capability was needed to make these proposals. In particular, structural simplification follows the existing competent-agent, risk-matched specificity and single-source rules; validation follows skill-creator's existing forward-testing guidance. Creating another skill to restate those rules would add overlap without a demonstrated benefit.

Some apparent verbosity protects documented behavior. Preserve council's independent preparation and dissent checks, the explicit-only host policy (`disable-model-invocation` and `agents/openai.yaml`), architecture-views' bounded rendering/verification loop, lifecycle-retro's evidence boundary and publication authorization, and adaptive-implementation's coordinator ownership of consequential decisions. The retro [pilot record](../engineering-retro/examples.md) documents reasons for its scope and overlap rules. [ADR 0003](../adr/0003-bundle-retrospective-dependencies-as-references.md) at the time required keeping upstream dependencies unmodified.

The README-linked council design/validation and architecture-review pilot documents are absent from this checkout; shipped references and available scenario records were used instead. The installed skill-creator is available on this host but is not shipped with these plugins; this evaluation does not establish availability on every consumer host.

## Validation after applying the findings

The applied why-review instructions match the tested revision byte for byte. The bundled council and why-review copies match their canonical files. Plugin validation passed for architecture `0.5.2`, engineering-workflow `0.2.3`, and visualisation `0.5.4`, and the four edited skill entrypoints passed skill validation.

Reconsider a new authoring skill when a real task exposes a gap in the existing guides.
