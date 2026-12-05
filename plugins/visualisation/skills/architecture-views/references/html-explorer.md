# HTML evidence explorer

Use this reference only when architecture exploration benefits from a visual. The generated HTML is disposable; the repository remains the source of truth.

## Visual workflow

The explorer uses:

- Cytoscape.js with ELK semantic layout for Logical, Development, and Physical graph views.
- Mermaid sequence diagrams inside the same HTML shell for Process scenarios where order matters.
- One renderer-neutral element catalog with stable IDs across tabs; view definitions contain membership, grouping, emphasis, layout preferences, and optional overview/detail navigation.
- Optional view families with one primary overview and narrowly scoped detail views linked by shared catalog identities.
- An optional comparison overlay where added, modified, and removed elements use halos and badges while connection colour and pattern retain their semantic meaning.

A soft threshold of roughly 25–35 visible nodes is a signal to split, group, or raise the level, not a hard cap.

When a candidate remains unreadable after bounded layout retries, prefer a view family over an overloaded graph: raise the overview one C4 level when that preserves the question, then add no more than two focused detail views. Same-level splits are valid when promotion would hide the answer. Keep the 4+1 perspective consistent unless the question genuinely requires a Process view.

For a focused question, generate one view with only the catalog and relationships needed for that slice. Make the first rendered preview available with its verification state before optional perspectives or presentation refinement. A preflight pass means schema-valid; a rendered preview still needs geometry, evidence, and exact-PNG inspection before it is verified.

Use a bounded candidate loop when the first layout has a concrete readability problem:

1. Run the [data and advisory complexity preflight](#preflight-and-regeneration) and generate the documented default layout.
2. Render the selected view at the intended sharing viewport and export its PNG.
3. Inspect diagnostics and the exact PNGs for labels, boundaries, routing, and initial fit.
4. Try at most five layout candidates per view, within a shared ten-minute budget for the entire family (including decomposition and all detail retries). Start with the authored default, then try right/spacious/orthogonal, down/spacious/orthogonal, right/spacious/straight, and down/spacious/straight, skipping duplicates. Preserve evidence and stop early when visual inspection passes. A verifier invocation has a 120-second ceiling; do not start another if the family budget is exhausted.
5. If all candidates remain unreadable, generate the bounded overview/detail view family described above. Preserve the best candidate and report whether the result is verified, has readability concerns, or could not be verified.

The verifier collects evidence for these decisions; it does not choose candidates or edit the architecture model autonomously. Treat exact post-layout geometry errors as candidate failures and follow the attached repair suggestion before retrying. Straight routing is the default. The [verification gate](#verification-gate) distinguishes automated geometry checks from routing checks that require visual inspection.

When retrying, keep a temporary log of the attempted profiles, PNG/report paths, and rejection reasons. Preserve the best candidate and record its selection reason. Inspect exports at 960 CSS pixels wide by default (override for the intended destination), targeting at least 12 CSS pixels for essential text and no obscured labels. The verifier's `visual inspection pending` result is not approval: only the inspecting agent may conclude `verified`. On budget exhaustion, report `readability concerns` for rendered but unsuitable output or `verification unavailable` when rendering could not be established.

Open the generated file in an available browser and inspect every view. An integrated browser such as T3 Code's file preview or VS Code's browser is sufficient; the viewer needs no specialized extension or Node runtime. When a browser surface is unavailable, the optional [headless verifier](../scripts/verify-architecture-explorer.mjs) can render the local file at a fixed target viewport, exercise the explorer, export every view, and return diagnostics. It requires Playwright and Chromium in the calling environment. The agent owns candidate selection and retries; the viewer does not run an autonomous optimizer.

If pinned browser dependencies cannot load, help the user enable access. If they decline or access remains unavailable, return the evidence-backed prose answer and disclose that the visual was not rendered.

## Renderer-neutral data

Save UTF-8 JSON in a fresh temporary directory through the host's file-writing tool, then use the [file-based generation recipe](#generate-from-a-saved-model). The generator embeds it in the shipped HTML template as Base64.

The root object has this shape:

```json
{
  "meta": {
    "title": "Architecture question",
    "question": "The one question these views answer",
    "repository": "display name",
    "repositoryRoot": "absolute/path/for/source/links",
    "generatedAt": "2026-12-05T08:30:00Z",
    "artifactId": "optional stable content identity",
    "primaryView": "optional-default-view-id"
  },
  "comparison": {
    "base": "base label",
    "head": "head label",
    "range": "optional exact range"
  },
  "catalog": [],
  "relationships": [],
  "views": []
}
```

Omit `comparison` for a current-state exploration. Its presence activates change-context rendering and requires non-empty `base` and `head` strings. Read [change-context.md](change-context.md) before authoring this mode.

### Catalog elements

Every element requires:

- `id`: stable across all views; namespace IDs such as `person:user`, `container:web`, or `module:billing`.
- `name` and `kind`: full evidence label and explicit architectural type.
- `displayName`: optional short label for graph/participant rendering. Keep `name` unchanged so the details panel and search retain the full source terminology.
- `evidenceState`: `observed`, `documented`, `inferred`, or `conflict`.
- `confidence`: `high`, `medium`, or `low`.
- `evidence`: zero or more `{ "path": "repo/relative/path", "line": 1, "note": "why this supports the claim" }` objects.

For change context, every element visible in a graph also requires `changeState`: `added`, `modified`, `removed`, or `unchanged`. `unchanged` means contextual rather than irrelevant and renders as **Context**. Omit `changeState` entirely for current-state artifacts.

Use `technology`, `scope`, `description`, and `responsibilities` when they add information. Put long descriptions, caveats, and evidence in the details panel, not the graph label. Regular graph nodes are rendered as structured cards: a kind icon and full kind label appear at the upper left, non-observed evidence state appears at the upper right, `displayName` (or `name` when omitted) is the primary text, and `technology` is a smaller italic secondary line. Observed is the implicit evidence state and has no mark in node cards, relationship labels, or evidence badges. Other evidence states retain their distinct symbols and colours. The detailed legend has separate Kinds and Evidence groups; its evidence key explicitly says `Observed (no mark)`. The kind group lists only kinds present in the active view. Current kind icons are Person `◉`, Client `▣`, Server `▥`, Artifact `▧`, External service `↗`, Data Store `▱`, and Queue `≋`; other kinds use the generic `◆`. Keep display labels and technology concise enough to survive the renderer's two-line truncation; the details panel remains the complete view.

### Relationships

Every relationship requires `id`, `source`, `target`, a specific directional `label`, `evidenceState`, `confidence`, and evidence. Add `displayLabel` when a shorter graph/sequence label improves readability; the full `label` remains visible in relationship details and search. Add `technology` for a protocol or mechanism and `explanation` for an inference or conflict. Both endpoints must exist in the catalog.

Use optional `type` to classify a relationship as `depends-on`, `calls`, `reads`, `writes`, `sends`, or `implements`. Omitted type defaults to neutral `depends-on`, preserving older artifacts. Choose one primary type, using the most specific meaning supported by evidence; do not guess from label keywords. Protocols such as HTTP belong in `technology`. Use `asynchronous: true` only when asynchronous delivery is established by evidence; it renders a dashed line. Other connections are solid. Containment uses compound boundaries. A Physical view may use a specific label such as "runs on" with a neutral dependency type.

The relationship palette is slate for dependencies, blue for calls, teal for reads, orange for writes, purple for sends, and pink for implements. Dark/light theme values live in the viewer's CSS tokens. Evidence uses label symbols and details without changing connection colour or pattern.

For change context, relationships visible in graph views require the same `changeState` values as catalog elements. Add `emphasis: "hero"` to the one relationship that best expresses the scenario; use `"muted"` only when a necessary relationship should recede. Omit `emphasis` for the normal treatment.

Do not infer temporal order from a static dependency. Process order belongs in a Process view supported by runtime code, tests, traces, or an explicitly labelled inference.

### Views

Every view requires `id`, `label`, `level`, exactly one `perspective`, `scenario`, and `renderer`. Use an empty `scenario` for a broad current-state view with no selected slice; change context requires a non-empty scenario.

Views may also include a `backView` id and `drilldowns` such as `{ "element": "container:web", "targetView": "web-components", "label": "Open web details" }`. These create a bounded overview/detail family without duplicating the catalog. `meta.primaryView` selects the initial overview; otherwise the first view is used.

For a graph view:

```json
{
  "renderer": "graph",
  "layout": { "direction": "RIGHT", "density": "BALANCED", "routing": "STRAIGHT" },
  "direction": "RIGHT",
  "nodes": [{ "id": "container:web", "parent": "system:product" }],
  "edges": ["relationship-id"],
  "drilldowns": [{ "element": "container:web", "targetView": "web-components", "label": "Open web details" }]
}
```

`direction` is `RIGHT` or `DOWN`. `layout.direction` takes precedence when both are present. `layout.density` is `COMPACT`, `BALANCED`, or `SPACIOUS`; `layout.routing` is `STRAIGHT` (the default), `CURVED`, or `ORTHOGONAL`. Curved edges use Cytoscape unbundled Bézier curves; ELK places the nodes, and Cytoscape draws the curves. Parent references create ELK compound boundaries. Nodes and edges reference the shared catalog; do not redefine elements inside a view.

For a Process sequence:

```json
{
  "renderer": "sequence",
  "participants": ["person:user", "container:web"],
  "mermaid": "sequenceDiagram\n  actor user\n  participant web\n  user->>web: Sends request"
}
```

Prefer Mermaid sequence syntax for ordered collaborations. The explorer normalizes participant aliases and message text before rendering, converts self-messages to readable Notes when necessary, and preserves the original Mermaid source in fallback diagnostics. If Mermaid still rejects it, report the parse line and deliver the ordered readable fallback rather than hiding the failure behind an error card. Use a graph view only when topology or branching matters more than time.

## Preflight and regeneration

Run the explorer's [data preflight](../scripts/preflight-architecture-explorer.mjs) before opening a preview. The generator and the browser run the same schema check. It rejects unknown fields, duplicate ids, missing endpoints, compound-parent cycles, invalid drilldowns, multiple hero relationships, and missing renderer fields. After layout, geometry checks report exact overlaps, label collisions, endpoint problems, and viewport overflow with suggestions such as shortening display labels or splitting a view.

When preview navigation fails or the preview surface is unavailable, record the host error and use the headless verifier if available. After recovery, reopen the latest generated path and compare the generator's fingerprint with `window.__architectureExplorer.diagnostics().artifact.fingerprint`. Where the preview accepts a query string, `?artifact-check=1&artifact=<expected-fingerprint>` makes a mismatch display **Stale architecture artifact**. A page that opens can instead report schema or dependency failure, or render the Mermaid fallback. Use the fingerprint for this check even when `meta.artifactId` stays the same across builds.

## Evidence and notation

Evidence state and architectural type are separate dimensions:

- **Observed**: source/configuration currently implements the claim.
- **Documented**: domain documentation or an accepted ADR states the claim.
- **Inferred**: evidence suggests the claim but does not establish it.
- **Conflict**: credible evidence supports incompatible readings.

Observed is the common baseline: omit its symbol from graph nodes and relationship labels. Show non-default evidence states with their symbols: `▤` documented, `?` inferred, and `≠` conflicting evidence. Separate relationship evidence symbols from the label with whitespace only, not punctuation. The compact footer groups connection types, changes when present, and evidence exceptions when present. The detailed dialog additionally explains kinds and the `Observed (no mark)` baseline. Keep the legend as the notation key; do not repeat the key as explanatory prose in the Details welcome panel. Keep accessible labels on each symbol.

Change state is a third dimension used only when `comparison` exists. Added, modified, and removed nodes and relationships use green, amber, and red halos with `+`, `Δ`, and `−` badges. Unchanged context has no change halo or badge. Relationship colour and line pattern retain their semantic meaning. Evidence remains in label symbols and the details panel. Do not use evidence state as a proxy for change state.

Use a minimal C4-inspired vocabulary:

- rounded rectangles for software systems, containers, components, services, and modules;
- a person pictogram for people, a cylinder/database pictogram for stores, and a queue pictogram for brokers/topics;
- labelled nested enclosures for groups and deployment nodes;
- an explicit `External` scope treatment rather than a separate external shape;
- directed relationships with action labels and protocol/mechanism where relevant;
- vendor/cloud/device icons only when explicitly requested or materially useful.

Type labels and the generated legend are authoritative. Shape, colour, border, and evidence marks are redundant cues; no meaning may depend on colour alone. UML-style symbols are informal visual shorthand, not formal UML semantics.

## Generate from a saved model

Write `model.json` directly with a file-writing tool (for example `apply_patch`). Keep the JSON out of shell arguments, PowerShell here-strings passed to a process, and inline scripts: large payloads can exceed Windows process-command limits. Keep the saved model after any failure and retry from that file.

With Node available, this command validates the saved model and writes a new self-contained HTML file:

```sh
node <skill-directory>/scripts/generate-architecture-explorer.mjs \
  --json <scratch-directory>/model.json --output-dir <scratch-directory>
```

Use the returned `html` path for preview and verification. Each build receives a fresh filename, and its content fingerprint identifies the embedded model. `verification: "not run"` explicitly labels the initial artifact; generation alone does not establish rendering or readability.

Without Node, PowerShell can embed the same saved JSON file. Set the three paths to the saved model, shipped template, and a fresh output filename, then run this short script:

```powershell
$encodedArchitecture = [Convert]::ToBase64String([IO.File]::ReadAllBytes($architectureJsonPath))
$explorerHtml = [IO.File]::ReadAllText($explorerTemplatePath).Replace(
    '__ARCHITECTURE_DATA_BASE64__',
    $encodedArchitecture)
[IO.File]::WriteAllText($explorerOutputPath, $explorerHtml, [Text.UTF8Encoding]::new($false))
```

The PowerShell fallback only substitutes data; run preflight separately when Node is available, or check browser-side validation before calling it schema-valid. Both preflight and the explorer accept UTF-8 JSON with or without a byte order mark. Use equivalent file and Base64 operations on other platforms. The template contains pinned CDN references for Cytoscape.js, ELK.js, the Cytoscape ELK adapter, and Mermaid; a browser executes them directly.

Do not put secrets, environment values, source excerpts, or other sensitive material in the HTML. It is a plain file whose Base64 payload is encoding, not encryption.

## Interaction contract

Hovering a graph element highlights its direct neighbours and relationships, preserving their compound boundaries and fading unrelated elements. Hover emphasis is temporary and respects search and evidence filters.

The HTML is a viewer; model editing is outside its scope. It provides pan/zoom/fit, ELK re-layout, direction/density/routing presets, search/focus, evidence filtering, tabbed views, element/relationship details, collapse/expand, theme selection, session-only dragging, overview/detail navigation, and PNG export of the active view. A compact legend below the diagram shows only relationship types, change states, and evidence exceptions present in the active view. The detailed legend and definitions remain in the closable Details dialog. Rendering diagnostics live in Tools; search, filters, layout and theme controls live in Tools. Both dialogs support Close and Escape and remain closed on initial load. The canvas retains the available viewport height without a permanent sidebar. Fit and zoom buttons work for both renderers; sequence diagrams can be enlarged and scrolled. Resizing or rotating the viewport refits the view without changing the model or layout preferences.

In sequence views, search highlights matching participant chips instead of graph nodes, and Enter opens the first match's details. Layout changes are session-only and scoped per view; theme changes and tab switches preserve them. `Re-layout` applies the current preferences. `Reset view` clears search, evidence filtering, collapse state, and the current view's layout overrides, restoring its documented defaults. It does not add, delete, or edit architecture claims. Node pinning is intentionally not part of this contract until constrained layout is proven safe.

Export prepares the complete active graph or sequence as a PNG Blob and displays it before saving. A visible footer includes the compact legend, title, question, C4 level, perspective, view, optional scenario and repository name, optional comparison range labels, the supplied generation timestamp, and the export timestamp in ISO UTC. Missing generation time is explicitly labelled "not supplied"; export time never substitutes for source generation time. Set `meta.generatedAt` at generation time in ISO UTC. Repository roots and source excerpts are not copied into the export footer. Explorer controls and the details panel are excluded. Both renderers use the same Download/Open/Share flow. Share is offered only when file sharing is supported and runs on a separate tap. The preview remains available if downloads or sharing are blocked; never equate a download request with a confirmed save. Images target 2× scale, capped at 4096 pixels per side and eight megapixels to bound mobile canvas memory. Each export receives a run-scoped unique filename. Treat the image as disposable and keep it outside the repository unless the user explicitly requests a repository artifact.

Source evidence renders as a visible repository-relative `path:line` plus an absolute `vscode://file/...:line:column` link. The visible path is the fallback when the browser blocks the VS Code protocol.

## Remote and mobile delivery

In T3 Code, the paths below refer to files on the machine running the thread, not the phone. Deliver an ordinary HTML link and Markdown image references, for example:

```markdown
[Open interactive architecture](/tmp/architecture-run/index.html)

![Architecture overview](/tmp/architecture-run/overview.png)

[Detailed sequence PNG](/tmp/architecture-run/sequence.png)
```

Use the client's file Preview or integrated browser. No additional server, upload, Tailscale configuration, or public URL is needed when the client already serves these files. Keep the generated HTML as a single file with embedded model data: host previews may not serve sibling files outside the workspace. Its pinned CDN scripts still need network access. If the client caches an older test, generate a fresh artifact filename.

For remote/mobile use, link the HTML with its absolute path on the thread's host and embed the inspected overview PNG. Add detail PNGs when they help answer the question, or link them to keep the response concise. Reuse exports from verification rather than rendering a second model. Introduce hosting or publication only when requested or the client's file delivery is unavailable. Keep final artifacts available after handoff; temporary links depend on the host and files remaining available.

A sandboxed web view may render the explorer while restricting downloads or native sharing. Its save behavior must be checked on that client; a local Chromium download test is not proof of an iPhone save. If browser saving fails, the user can use the PNG already delivered in chat. Do not weaken host security policies to enable downloads.

The packaged verifier exports one PNG per view, plus display previews and diagnostics:

```sh
node <skill-directory>/scripts/verify-architecture-explorer.mjs \
  --html /tmp/architecture-run/index.html \
  --output-dir /tmp/architecture-run/exports \
  --width 390 --height 700
```

Playwright and its Chromium browser are optional host dependencies. Check configured `ARCHITECTURE_PLAYWRIGHT_MODULE` (module entry path) and `ARCHITECTURE_CHROMIUM_PATH` (browser executable) first; avoid broad user-directory searches. If no configured installation is available, use an existing host browser or install Playwright in the calling environment. Machine-specific paths belong in the host configuration.

Standard output is a compact JSON result with `status`, `automatedChecks`, `failedViews`, `errorCounts` (`geometry`, `sequence`, `exports`, `console`, `page`, `preflight`), `failureKind`, `error`, `artifact`, `exports`, and the full JSON `report` path. Use these documented keys to decide the next action. Load the detailed report only to investigate a failure; `--full-report` also prints it. Exit codes are 0 for automated checks passed with visual inspection pending, 1 for an invalid artifact or failed verification, and 2 for unavailable verification. A degraded sequence or a missing PNG export fails automated checks even without a console error. The detailed report includes the export error for each affected view.

Use the actual PNG and `displayPreview` paths in `exports` for inspection and delivery. Inspect the exported images at the sharing width and the viewer at the intended phone viewport; these are separate readability checks. Preserve final artifacts after delivery and explain temporary retention when relevant.

## Theming contract

- Dark mode is the default for the HTML and exported PNGs, independent of the host's light/dark preference. Honor an explicit light-theme request. Tools → Theme offers light and automatic modes; an export follows the selected theme. Per-artifact verification preserves the initial theme; regression checks restore it after exercising theme controls.
- Colours, shadows, and grid lines are defined exactly once each in `:root` (light) and `:root[data-theme="dark"]`. An inline head script sets dark `data-theme` on `<html>` before first paint. The Theme control updates it; `prefers-color-scheme` changes apply only in automatic mode. There is no CSS `@media` mirror to keep in sync.
- `color-scheme` follows `data-theme`, so native controls (inputs, select, scrollbars) match the chosen theme rather than the OS default.
- Renderers source every colour and font from `palette()`, which reads the CSS custom properties at render time. Never hard-code colours or font stacks in Cytoscape styles, generated SVG node cards, or Mermaid configuration.
- Change-context colours are defined in the same light and dark palette blocks as evidence colours. In comparison mode, change colours override ordinary evidence colouring while inferred and conflict glyphs remain visible.
- Mermaid sequence diagrams use `theme: 'base'` with `themeVariables` derived from `palette()`; stock Mermaid themes (`neutral`, `dark`) clash with the shell.
- Re-render the active view after every theme change so `palette()` is re-read; the re-render preserves search text, collapsed boundaries, and selection. New visual states ship light and dark values together in the `:root` blocks, and no meaning may depend on colour alone.

## Verification gate

Before final delivery:

1. Run preflight and render every delivered view at the intended viewport. Require no schema, renderer, console, or exact geometry errors. Check the compact verifier result; failed or unavailable checks remain explicit.
2. Check load-bearing claims, descriptions, evidence states, confidence, source links, and shared participant identities against the saved evidence. For change context, confirm the range, change states, and scenario focus.
3. Inspect each exact exported PNG at sharing width for readable text, complete boundaries, unobscured labels, and routing. A rendered preview or automated pass alone is not visual approval. Apply the bounded layout loop only where needed.
4. Open the final local HTML or client file preview and confirm the artifact fingerprint. For mobile delivery, check the intended viewport and control reachability. Distinguish stale content, schema failure, Mermaid failure, missing dependencies, and preview-host loss; rendering success does not prove client saving works.

Reusable viewer interaction checks belong to plugin maintenance, rather than every generated artifact. The automated Architecture views workflow runs the generation, explorer, interaction, and delivery suites on Ubuntu. To run them locally, use `npm ci`, `npx playwright install chromium`, then `npm test` from the skill's `scripts` directory. The explorer suite uses `--regression-controls` to exercise layouts, reset, filters, and themes; the other browser suites cover selection, collapse, navigation, dragging, mobile controls, exports, and dependency failures. Re-run these suites when changing the viewer or verifier.

Use the [visual workflow](#visual-workflow) for candidate selection and time bounds. Complexity diagnostics are advisory; the agent must inspect the exact exported PNG before calling a candidate verified.

The graph diagnostics check exact rendered leaf-node overlap and clearance, relationship-label collisions and clearance, label-geometry availability, fitted viewport containment, valid edge endpoints, configured taxi direction, and straight-edge obstruction by nodes or other relationship labels. An exact geometry error fails automated verification; node clearance below 8 pixels and label clearance below 4 pixels remain warnings. Curved views report `bezier-endpoints-and-labels-only`; curve obstruction, shared corridors, and route rhythm require visual inspection. For orthogonal views, Cytoscape's taxi renderer does not expose its internal bend points. Diagnostics therefore report `taxi-endpoints-and-labels-only`, and taxi segment obstruction, shared corridors, border runs, and route rhythm must remain pending visual inspection rather than being inferred from ELK's discarded route geometry.

If any visible claim lacks evidence, remove it or label the inference before delivery.
