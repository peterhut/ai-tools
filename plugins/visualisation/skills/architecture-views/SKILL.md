---
name: architecture-views
description: Explain or visualize codebase architecture. Use for architecture overviews, runtime collaborations, deployment topology, or a change's architectural context.
---

# Architecture Views

When changing the shipped viewer or verifier, use the [viewer maintenance guide](references/viewer-maintenance.md).

Answer one architecture question from the repository or one comparison range. Treat every visualization as a disposable projection of evidence, not as a second architecture model.

## Choose the projection

- **Current state** answers what exists or how it works now. This remains the default.
- **Change context** locates one change scenario in the system between a base and head. Use it for a branch, pull request, commit range, or working-tree change, and read [references/change-context.md](references/change-context.md) before exploring the diff.

## Frame the question

Choose three coordinates for each view:

- **C4 level**: Landscape/Context, Container, Component, or Code/module.
- **4+1 perspective**: exactly one of Logical, Process, Development, or Physical.
- **Scenario**: a scope or highlight within that perspective, derived from the question and available evidence; never another level or perspective.

Infer omitted coordinates from the question and audience. Ask only when different choices would materially change the answer. If the question needs multiple perspectives, create coordinated, perspective-pure views with shared element identities. Read [references/dimensions.md](references/dimensions.md) when choosing or explaining coordinates.

For a focused scenario already diagnosed in the conversation, reuse that evidence and start with one view. Recheck only claims affected by subsequent changes; add another perspective only when it materially answers the question.

## Explore

1. Read applicable `AGENTS.md` files, then the glossary (`GLOSSARY-MAP.md`/`GLOSSARY.md`, or the repository's own, such as `CONTEXT.md`) and relevant ADRs when present. Domain docs supply terminology and intent; they do not override contradictory current code.
2. Follow high-signal evidence from broad to narrow: manifests and project references, runtime/deployment configuration, entry points and composition roots, then only the modules needed for the question. When selected, use the scenario to bound the relevant slice rather than treating all available evidence as diagram content. For Process, trace the selected scenario end to end.
3. Maintain a scratch evidence map. Every element and relationship must be observed, documented, inferred, or in conflict, with confidence and source evidence. Surface contradictions instead of reconciling them silently.

Read [references/discovery.md](references/discovery.md) before a broad scan, scenario trace, or claim about Development/Physical structure.

## Represent

Use prose alone when it answers the question clearly. Keep each view perspective-pure and use coordinated views only when they materially answer the named question.

When a visualization materially improves the answer, read [the HTML explorer guide](references/html-explorer.md) and use the shipped [evidence explorer](assets/architecture-explorer.html). The guide defines the renderers, data contract, bounded layout workflow, verification gate, and artifact delivery. PNG companions use the same evidence and layout. Use another renderer only when the user explicitly requests it; repository use of another diagramming tool is not an implicit switch.

## Keep it ephemeral

Build visual artifacts in a fresh OS temporary directory unless the user explicitly requests a repository artifact. Generate from current evidence on every run. Keep architecture inventories, models, caches, and diagrams in disposable scratch space unless a repository artifact is requested.

## Deliver

State the selected level and perspective, plus the scenario when one scopes the view; for change context, also state the comparison range. Answer the architecture question, cite the load-bearing source files and ADRs, and distinguish observed reality, documented intent, inference, and conflict.

For a visual, deliver the artifacts and verification status using the explorer guide. When rendering is unavailable, return the evidence-backed prose answer and disclose that the visual was not rendered. Suggest an adjacent perspective only when it would help the user make a decision or choose what to investigate next. Generate it only if requested.

The exploration is complete when the answer resolves the named question with supported claims and no unrelated detail. A delivered visual also needs supported nodes and edges and must satisfy the explorer's verification gate.
