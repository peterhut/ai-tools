# AI Tools

Small tools and Codex plugins for working with coding agents.

This repository currently contains:

- `AgentAwake`, a Windows utility that keeps the computer awake while Codex or OpenCode is active.
- `SpotifyPlaylistManager`, a C# CLI for Linux and Windows that exports playlists, adds reviewed CSV selections, and reports track variations.
- A repo-local plugin marketplace for both Codex and the GitHub Copilot CLI.
- The `visualisation` plugin, whose first skill is `architecture-views`.
- The `architecture` plugin, with `assess-maintainability`, `why-review`, and `council`.
- The `engineering-workflow` plugin, with `adaptive-refinement`, `adaptive-implementation`, and `lifecycle-retro`.
- The `core` plugin, with horizon scanning, decision research, knowledge curation and shared work item context for GitHub and Azure DevOps.

## Repository layout

```text
.
├── .agents/plugins/marketplace.json       # Repo-local Codex marketplace
├── .github/plugin/marketplace.json         # Repo-local Copilot CLI marketplace
├── plugins/visualisation/                  # Marketplace plugin package
│   ├── .codex-plugin/plugin.json           # Codex plugin manifest
│   ├── plugin.json                         # Copilot CLI plugin manifest
│   └── skills/architecture-views/          # Skill, scripts, references, and HTML asset
├── plugins/architecture/                   # Architecture assessment plugin
│   ├── skills/assess-maintainability/      # Maintainability and history guidance
│   ├── skills/why-review/                  # Decision discovery and rationale questions
│   ├── skills/council/                     # Tradeoff review and primary references
│   └── explicit-skills/council/            # Copilot/Cursor invocation wrapper
├── tools/AgentAwake.cs                     # File-based .NET utility
├── tools/SpotifyPlaylistManager/           # Cross-platform .NET 10 CLI
└── README.md
```

## AgentAwake

`tools/AgentAwake.cs` is a file-based .NET 10 program for Windows. It requests
`PowerRequestSystemRequired` while either coding agent is working, so the PC does not
enter system sleep during an active session. It does not request `DisplayRequired`,
so the normal display timeout remains unchanged.

The program polls once per minute and considers Codex active when it finds either:

- A Codex session transcript under `%USERPROFILE%\.codex\sessions` updated within the last minute.
- A Codex thread-writer lock under `%USERPROFILE%\.codex\thread-writer-locks` whose matching
  transcript has been updated within the last 35 minutes. This grace period is slightly
  longer than T3 Code's roughly 33-minute session-reaper window.
- A recent timestamp from the optional `--touch` signal file.

The utility still reports a held writer lock whose matching transcript has been idle for
at least 35 minutes, but labels it **held but idle** and does not keep the computer awake
for that lock. The lock file is never deleted or modified.

Each periodic `Check` line reports two different transcript views: the writer-lock entries
show the age of each lock's matching transcript, while `recent activity` shows the newest
activity found anywhere under the sessions directory (or from `--touch`). Therefore a
recent activity of `yes` does not imply that every listed writer lock has a recent
transcript. Held-lock entries also include the Windows probe result; `sharing violation`
or `lock violation` means another handle prevented the exclusive probe from opening.

It considers OpenCode active when `/session/status` reports a `busy` or `retry` session
on a local `opencode.exe` server. An idle server, including one kept alive by T3 Code
between conversations, does not keep the PC awake. Each check reports the number of
busy sessions and local servers; if a server responds but its status cannot be read, the
check reports that status as unknown and does not count it as active.

When both agents become idle, the utility reads the active Windows power plan's
AC/battery **Sleep after** setting and keeps the system awake for that remaining
interval. If the setting is **Never**, the request remains active until the program
stops. A final activity check occurs before releasing the request.

### Run

Requirements: Windows and the .NET 10 SDK.

```powershell
dotnet run .\tools\AgentAwake.cs
```

Stop it with `Ctrl+C`; this releases the power request immediately.

### Optional activity signal

Most desktop and IDE Codex activity updates session transcripts automatically. For a
CLI workflow that does not, call the lightweight signal mode from a Codex `notify`
hook or another wrapper:

```powershell
dotnet run .\tools\AgentAwake.cs -- --touch
```

This only updates `%USERPROFILE%\.codex\codex-awake.activity`. The long-running
instance observes the timestamp on its next poll; it does not modify Codex, OpenCode,
or Windows power-plan configuration.

### Self-test

The Windows power-request recovery behavior can be exercised without putting the PC
to sleep:

```powershell
dotnet run .\tools\AgentAwake.cs -- --self-test
```

## Spotify playlist manager

`tools/SpotifyPlaylistManager` is a personal .NET 10 CLI for Linux and Windows. It
exports ordered playlist entries, searches Spotify for title/artist CSV rows,
generates an editable review CSV, adds the selected track IDs to an existing
playlist, and reports groups of track variations. Additions skip exact IDs already
present; different releases and remixes remain eligible. It does not create
playlists or remove tracks.

See [setup and usage](docs/spotify-playlist-manager/usage.md) to register a personal
Spotify app, sign in, and use the resolve → review → add workflow.

```sh
dotnet run --project tools/SpotifyPlaylistManager -- help
dotnet run --project tests/SpotifyPlaylistManager.Tests
```

## Codex plugin marketplace

The repository marketplace is defined in
[`.agents/plugins/marketplace.json`](.agents/plugins/marketplace.json). It currently
publishes four plugins:

### Roles and shared capabilities

Roles describe a contribution, not a lifecycle phase or a person: the same
participant can switch roles, and Analysis can recur during an incident in
Operate. The table maps the **current** skills to their proposed homes; these
homes are a design direction, not installable packages unless noted.

| Proposed home | Current skills and package | Typical users |
| --- | --- | --- |
| Role: `analysis` | `adaptive-refinement` in `engineering-workflow` | Analysis; also Development and Operations when clarifying a need |
| Role: `development` | `adaptive-implementation` in `engineering-workflow` | Development, with Review for independent assessment |
| Role: `review` | `council`, `why-review`, `assess-maintainability` in `architecture` | Review; Analysis and Development can request an assessment |
| Shared: `core` | `work-item-context` in `core` | All roles, for continuity |
| Shared: `knowledge` | `scout`, `research`, `curate` in `core` | All roles and non-engineering teams |
| Shared: `improvement` | `lifecycle-retro` in `engineering-workflow` | All roles, at handovers and after work |
| Shared: `visualisation` (available today) | `architecture-views` in `visualisation` | Analysis, Development, Review and Operations |

Domain modeling, technical design, slicing and skill-authoring guidance already
exist as bundled references within `engineering-workflow`, not standalone
marketplace skills. Impact analysis, a dedicated authoring skill, cross-work-item
factory retrospectives and improvement evaluation are future capabilities, not
available plugins. Decision records and handovers are existing practices, not
separate Core skills. `operations` is also future: release verification, incident
diagnosis and recovery checks have no dedicated plugin here.

**Decision: document the categories first; migrate packages separately.** Today
both [Codex](.agents/plugins/marketplace.json) and
[Copilot CLI](.github/plugin/marketplace.json) list `core`, `architecture`,
`engineering-workflow` and `visualisation`, not the proposed role packages.
Codex exposes package descriptions through plugin manifests; Copilot's listing
describes their current contents. Documentation makes roles discoverable without
breaking installs or duplicating skills, but users still install broader packages
and cannot choose only knowledge or improvement. Splitting would improve focused
discovery and reuse, at the cost of more installs, dual-host manifests, reference
maintenance, duplicate-name conflicts and a compatibility period. Test real
host discovery and installation effort before committing to that cost.

For example, after adding this repository marketplace from its root, a tracked
feature can use these **existing** packages (omit optional ones):

```sh
codex plugin marketplace add .
codex plugin add engineering-workflow@ai-tools
codex plugin add core@ai-tools
codex plugin add architecture@ai-tools
codex plugin add visualisation@ai-tools
```

```sh
copilot plugin marketplace add .
copilot plugin install engineering-workflow@ai-tools
copilot plugin install core@ai-tools
copilot plugin install architecture@ai-tools
copilot plugin install visualisation@ai-tools
```

Start a new session after installation. Core is separately installed for
tracked continuity, not automatically installed by Engineering Workflow.
Architecture is optional for standalone review, and visualisation is optional;
Engineering Workflow already bundles its review references. Install Core alone
for knowledge work, or Engineering Workflow alone for a standalone retro.
These commands do not configure tracker access or grant permission to write.

#### Walkthrough and gaps

1. **Analysis:** use `$engineering-workflow:adaptive-refinement` in Codex or
   `/engineering-workflow:adaptive-refinement` in Copilot. With a governing item,
   `work-item-context` loads scope and decisions; record authorized agreed intent,
   acceptance criteria and open decisions. Research and visualisation can help
   investigate, but do not decide for the owner.
2. **Development to PR:** use adaptive implementation to align with those
   decisions, design and slice as needed, implement, verify and review the
   integrated change. Link evidence and a handoff to the item when authorized;
   deliver the agreed PR and run the feature retro.
3. **Independent Review:** in a fresh session, recover scope and decisions from
   the item and PR, independently inspect the change before the implementer's
   rationale, then use `why-review` for consequential unexplained choices or
   `council` for tradeoffs when warranted. Disclose missing evidence rather than
   treating the prior session's account as independent verification.
4. **Operate:** for an incident, Analysis can reconstruct symptoms, decisions
   and unresolved questions with work-item context and Research; visualisation
   can help inspect the affected structure. Hand off evidence and recovery
   status under the applicable permissions. This is not a tested incident or
   recovery procedure.

This is a reasoned walkthrough of existing guidance, not a live end-to-end host
test. Deliver has integrated verification and PR handoff but no dedicated
release-readiness or deployment verification skill. Operate lacks dedicated
incident triage, recovery and post-release checks. The existing
[workflow scenarios](docs/knowledge-and-exploration/workflow-evaluation.md)
and [retro examples](docs/engineering-retro/examples.md) cover narrower cases.

#### Dependencies and migration compatibility

- Workflows use the separately installed `work-item-context` for tracked work.
  If unavailable, refinement and implementation disclose the gap and proceed
  with accessible evidence in standalone mode; do not imply tracker continuity
  or automatic installation. The same disclosure applies to tracked retros.
- Engineering Workflow's council, why-review and upstream guidance are bundled
  references, not separately installed skills. Council itself requires separate
  reviewer contexts; parallel implementation requires isolated checkouts.
  Visualisation can return evidence-backed prose when rendering dependencies
  fail. If optional Research or visualisation is unavailable, investigate with
  accessible sources or prose, identify gaps and do not claim its output.
- Knowledge skills address a team, domain or enterprise and can be used without
  engineering workflows; one-off Scout and standalone Research need no tracker.
  Recurring Scout and tracked Research use work-item context; preserve those links
  and the shared Capture reference if knowledge moves out of Core. Curate uses
  existing knowledge and permissions. `lifecycle-retro` accepts conversation or
  work-item evidence, but its bundled engineering and skill-improvement guidance
  limits any claim of general non-engineering applicability; pilot a general
  improvement package separately.
- [#43](https://github.com/peterhut/ai-tools/issues/43) owns the proposed manual
  cross-work-item factory retro and later evaluation of improvements. Coordinate
  evidence, ownership and any generalization there; do not present proposals or
  adopted guidance as validated outcomes or add a separate backlog here.

For separately tracked migrations, keep `architecture` as the compatibility
entry for the proposed Review skills, and `engineering-workflow` for Analysis,
Development and the retro; keep the existing `core` knowledge invocations
working while introducing `knowledge`. Retain `visualisation` and narrow Core
to continuity only after a supported transition. Keep one canonical skill
implementation; a compatibility wrapper or other host-supported alias must
resolve its references and preserve old names without ambiguous duplicate
discovery. Validate that mechanism on both hosts before removing anything;
if no reliable alias exists, retain the old package until a migration path is
agreed, rather than promising transparent renames. Publish a deprecation window
and replacement instructions before removal.

Migration acceptance must check both marketplace listings, both plugin manifests,
Codex cache refresh and new-session discovery, Copilot explicit wrappers and skill
picker, existing and replacement invocation names, relative references, standalone
and missing-shared-skill paths, and an independent fresh-session handoff. Preserve
the bundled council/why-review copies until a replacement dependency mechanism is
verified; see the [dependency maintenance instructions](docs/adaptive-implementation/dependencies.md).
Track the Review, workflow, knowledge and improvement migrations separately
from this evaluation; no package move or compatibility alias is implemented here.

### `core`

Use [`scout`](plugins/core/skills/scout/SKILL.md) to spot developments that
matter to a team, domain or enterprise. Ask `$core:scout` in Codex or
`/core:scout` in Copilot for a one-off scan or supply the unit's recurring
work item to compare against previous findings. The caller schedules runs
and decides which questions to pursue.
See the [Scout evaluation](docs/knowledge-and-exploration/scout-evaluation.md).

Use [`research`](plugins/core/skills/research/SKILL.md) to weigh existing evidence
for a decision. For example, ask `$core:research` in Codex or `/core:research` in
Copilot whether a service entering preview changes a previous recommendation.
Research can work standalone or with a tracked question. It proposes tests when
evidence runs out and uses [Capture](plugins/core/references/capture.md) for
checkpoints and reusable reports. Publishing requires explicit authorization.
See the [Research evaluation](docs/knowledge-and-exploration/research-evaluation.md).

Use [`curate`](plugins/core/skills/curate/SKILL.md) to review a finding or a
collection. For example, ask `$core:curate` in Codex or `/core:curate` in Copilot
to check which guidance a new release affects. Curate preserves the original
evidence and distinguishes factual errors from changes in applicability.
See the [Curate evaluation](docs/knowledge-and-exploration/curate-evaluation.md).

Use [`work-item-context`](plugins/core/skills/work-item-context/SKILL.md) for work
tied to a GitHub issue or Azure DevOps work item. It loads current scope and
decisions, refreshes them before consequential actions, and records authorized
checkpoints so another session can resume. It preserves human judgment when
workflow state and requirements conflict.

Install with `codex plugin add core@ai-tools` or
`copilot plugin install core@ai-tools` after adding this marketplace, then start a
new session. Core skills support automatic discovery. Invoke work item context with
`$core:work-item-context` in Codex or `/core:work-item-context` in Copilot.
Repository setup uses `docs/agents/issue-tracker.md`; see the
[configuration examples](plugins/core/skills/work-item-context/references/configuration.md).
Installation does not create tracker configuration or authorize tracker writes.

Adaptive refinement, adaptive implementation, and lifecycle retro use this
separately installed skill for tracked work. They report missing Core access
and can continue standalone. See the [design](docs/work-item-context/design.md),
[validation scenarios](docs/work-item-context/scenarios.md), and
[host limitations](plugins/core/skills/work-item-context/references/hosts.md),
including the documented M365 import path and its connector requirements.

### `engineering-workflow`

Invoke [`adaptive-refinement`](plugins/engineering-workflow/skills/adaptive-refinement/SKILL.md)
to investigate a proposed change, clarify decisions with the responsible people,
or resume refinement across roles. Use it with a GitHub or Azure Boards work item
or directly from a conversation. It can hand off agreed requirements to developer
design while recording decisions that still need attention.

Use `$engineering-workflow:adaptive-refinement` in Codex or
`/engineering-workflow:adaptive-refinement` in Copilot.
See the [design](docs/adaptive-refinement/design.md),
[validation scenarios](docs/adaptive-refinement/scenarios.md), and
[Microsoft 365 and Teams assessment](docs/adaptive-refinement/host-compatibility.md).

Invoke [`adaptive-implementation`](plugins/engineering-workflow/skills/adaptive-implementation/SKILL.md)
to align and deliver an engineering change from an idea, issue, or existing spec.
The coordinator scales design and implementation independently, reviews the
integrated change, and runs one feature retrospective. Confirm PR or local
delivery during alignment. The planning council needs independent reviewer
contexts, and parallel implementation needs isolated checkouts.

Use `$engineering-workflow:adaptive-implementation` in Codex or
`/engineering-workflow:adaptive-implementation` in Copilot.
See the [workflow scenarios](docs/adaptive-implementation/scenarios.md) and
[dependency instructions](docs/adaptive-implementation/dependencies.md).

Invoke [`lifecycle-retro`](plugins/engineering-workflow/skills/lifecycle-retro/SKILL.md)
at a meaningful handover to capture useful process observations, or to review
completed work and propose improvements. Adaptive refinement and adaptive
implementation use the handover mode where useful. A feature retrospective can
start from work-item and PR records in a fresh session. Ask for a supplement
when later human PR feedback changes the readout, or for adaptive refinement to
scope and test a proposed skill change. Standalone analysis defaults to read-only.
Scoped comment permission lets the workflow record findings and links. Applying
a lesson or filing an issue requires an explicit request for that action.

After adding the marketplace, install with
`codex plugin add engineering-workflow@ai-tools` or
`copilot plugin install engineering-workflow@ai-tools`. Start a new session.
Use `$engineering-workflow:lifecycle-retro` in Codex or
`/engineering-workflow:lifecycle-retro` in Copilot.
See the [examples and pilot results](docs/engineering-retro/examples.md).
The ADRs explain [lesson promotion](docs/adr/0002-separate-retrospectives-from-lesson-promotion.md)
and [upstream packaging](docs/adr/0003-bundle-retrospective-dependencies-as-references.md).

### `architecture`

The plugin at [`plugins/architecture`](plugins/architecture) packages
[`assess-maintainability`](plugins/architecture/skills/assess-maintainability/SKILL.md),
[`why-review`](plugins/architecture/skills/why-review/SKILL.md), and
[`council`](plugins/architecture/skills/council/SKILL.md).

`assess-maintainability` investigates architectural maintainability using a supplied PR, Git range, or
subsystem question. Without a range it surveys the latest 50 first-parent commits,
then inspects a few relevant areas of code and history.

The assessment prioritizes change pressure and evidence of worsening structure.
It distinguishes present concerns from demonstrated degradation, checks inferred
boundaries against code and architectural intent, and produces maintenance
recommendations with trade-offs and revisit conditions. Co-change and file size
are investigation signals; a report with no recommendations is valid.

Example requests:

- `Use $assess-maintainability to assess this repository's recent history.`
- `Use $assess-maintainability to investigate recurring changes around subscription recovery.`
- `Use $assess-maintainability on this commit range and recommend maintenance priorities.`

`why-review` discovers consequential choices in a PR, branch, commit range, or
working-tree diff that deserve an explanation. It reads requirements and the diff
before the implementer's rationale, then checks repository context and existing
justifications. It returns a few code-grounded questions about unresolved
assumptions, alternatives, and tradeoffs; an empty result is valid. It runs with
ordinary repository tools and one reviewer, without requiring other skills or
models. It produces questions rather than a general code review or merge verdict.
Supply a plan to compare against the implementation after the initial discovery pass.

Example requests:

- `Use $why-review on this PR to surface non-obvious implementation decisions.`
- `Use $why-review on this branch against main, using the linked issue as requirements.`
- `Use $why-review on my working-tree changes to ask which assumptions need justification.`

Its [research reference](plugins/architecture/skills/why-review/references/research.md)
connects the workflow to existing rationale and review skills, code-review research,
and the limits of reconstructing intent. Review output stays in the conversation;
it does not automatically create documentation or post PR comments.

`council` is explicitly invoked to review an implemented change's quality-attribute
tradeoffs and proportionality. A moderator proposes an amendable agenda; three
separate reviewers privately prepare with different attribute emphases, then answer
concrete objections. Different model families are preferred but optional. Actual
subagents are required, and their availability depends on the host.

The council evaluates concrete scenarios, alternatives, sensitivity points, and
countervailing complexity or operational cost. It preserves meaningful dissent and
suspends conclusions that depend on missing user requirements. The user receives a
concise account before recommendations and necessary clarification questions, after
internal discussion. Outputs are recommendations and eligible proposed ADR drafts;
the review does not authorize implementation changes. A fresh moderator is optional.

Example council requests:

- `Use $council to review this branch against main.`
- `Use $council to evaluate this working-tree change, focusing on recovery and simplicity.`
- `Use $council with a fresh moderator to review this PR.`

The [primary-source guide](plugins/architecture/skills/council/references/sources.md)
explains the ATAM foundation, Matt Pocock and pstack precedents, model studies, and
moderation/reporting sources. These foundations do not validate the complete AI
workflow; see the [design](docs/council/design.md) and
[validation record](docs/council/validation.md) for the actual scope and limits.

Install from the repo-local marketplace with `codex plugin add architecture@ai-tools`
or `copilot plugin install architecture@ai-tools` after adding the marketplace as
described below. In Copilot, invoke council explicitly as `/council` (or select its
namespaced entry in the skill picker). Codex uses the skill's `allow_implicit_invocation: false`
policy; the Copilot manifest searches the
[explicit-invocation wrapper](plugins/architecture/explicit-skills/council/SKILL.md)
first, before the canonical skills. The wrapper loads the same instructions and
references inside the plugin. This avoids duplicating the workflow while satisfying
the different metadata contracts. The wrapper can also be made available in a
supported Cursor skill location, retaining the full plugin layout or a directory
symlink into that layout; copying the wrapper alone omits its required shared files.
Cursor marketplace packaging is not included in this repository.

`assess-maintainability` uses ordinary repository tools and existing checks;
it requires no analysis service and does not apply refactors or create issues.
Assessment output stays in the conversation unless a saved artifact is requested.

The skill uses information hiding and evolutionary coupling as its research
foundation, with CodeScene-inspired hotspot and trend interpretation. Its
[signal guide](plugins/architecture/skills/assess-maintainability/references/signals.md)
separates activity, structural concerns, and evidence of worsening. Available
CodeScene results are optional inputs; the skill does not invent Code Health scores.

A PowerShell 7 [history collector](plugins/architecture/skills/assess-maintainability/scripts/Get-MaintainabilityHistory.ps1)
produces JSON with change frequency, co-change counts, directional proportions,
and declared filters. See the [history guide](plugins/architecture/skills/assess-maintainability/references/history.md)
for invocation and limitations. Run its dependency-free integration checks with:

```powershell
pwsh -NoProfile -File plugins/architecture/skills/assess-maintainability/scripts/Test-MaintainabilityHistory.ps1
```

The plugin is experimental. See the [design and research](docs/architecture-review/design.md)
and [Photonic pilot](docs/architecture-review/photonic-pilot.md) for evidence and
evaluation limits. Maintainer adjudication is required before claiming usefulness.

### `visualisation`

The plugin is at [`plugins/visualisation`](plugins/visualisation) and its manifest is
[`plugin.json`](plugins/visualisation/.codex-plugin/plugin.json). It packages the
`architecture-views` skill from [personal-finance PR 11](https://github.com/peterhut/personal-finance/pull/11).

The skill can answer architecture questions about the current codebase and can also
place a branch, pull request, commit range, or working-tree change in context. It
produces disposable, evidence-backed views using:

- Graph views for logical, development, and physical perspectives.
- Mermaid sequence diagrams for process scenarios.
- Search, filtering, inspection, collapse/expand, themes, and PNG export in the HTML viewer.
- Session-only layout presets for direction, density, and routing, plus bounded overview/detail navigation for complex architecture questions.

The viewer uses pinned browser dependencies loaded from jsDelivr. If those dependencies
cannot load, the skill returns an evidence-backed prose fallback rather than silently
creating an unverified diagram. Generated explorer files are temporary unless a user
explicitly requests a repository artifact.

Run the browser-independent preflight before opening a generated artifact. It validates
schema references, graph endpoints, compound-parent cycles, duplicate entries, and
renderer-specific fields without needing Playwright or a browser:

```powershell
node .\plugins\visualisation\skills\architecture-views\scripts\preflight-architecture-explorer.mjs --html .\path\to\architecture.html
```

Use optional `displayName` and `displayLabel` fields for concise rendered labels while
keeping full source terminology in the evidence details and search. Sequence input is
normalized to Mermaid-safe aliases and has a readable ordered fallback when rendering
still fails.

### Optional headless verification

When no collaborative browser is available, the agent can use the optional verifier to
open a generated local explorer, exercise the controls, export every view, and write a
diagnostic report. It requires the `playwright` package in the calling environment; the
explorer itself still requires no Node runtime or local server.

```powershell
node .\plugins\visualisation\skills\architecture-views\scripts\verify-architecture-explorer.mjs --html .\path\to\architecture.html --output-dir .\verification
```

The verifier uses a fixed 1366×768 target by default. Override it with `--width` and
`--height` when the intended sharing surface has a different size. Exported files use
unique names per attempt so an inspected PNG cannot block a later verification run.
Use `--simulate-deps-failure` to verify the documented dependency-failure fallback.
The report distinguishes automated checks from visual approval and remains `visual inspection pending` after successful checks. It fails on exact post-layout node overlap, label collisions or unavailable label geometry, viewport overflow, invalid endpoints, mismatched taxi direction, and straight-edge obstruction; sub-8-pixel node clearance and sub-4-pixel label clearance are warnings. Cytoscape taxi bends are not exposed, so orthogonal segment obstruction, corridor, border-run, and route-rhythm checks remain explicitly pending visual inspection. Inspect each exact export and its 960-pixel-wide display preview; use `--display-width` to match another destination. A run has a 120-second ceiling. Set `ARCHITECTURE_PLAYWRIGHT_MODULE` to an installed Playwright entry module and `ARCHITECTURE_CHROMIUM_PATH` to an existing Chromium executable when normal package/browser discovery is unavailable.

Run the browser regression suites with the same dependencies:

```powershell
node .\plugins\visualisation\skills\architecture-views\scripts\test-architecture-explorer.mjs
node .\plugins\visualisation\skills\architecture-views\scripts\test-architecture-interactions.mjs
node .\plugins\visualisation\skills\architecture-views\scripts\test-architecture-delivery.mjs
```

They cover explorer initialization and exports, graph interactions, and responsive local/mobile delivery. Test artifacts are retained in fresh temporary directories.

### Install locally (Codex)

From the repository root, add the repo marketplace and install the plugin:

```powershell
codex plugin marketplace add .
codex plugin add visualisation@ai-tools
```

After installing or updating a plugin, start a new Codex thread so the new skill
definition is picked up.

### Install locally (GitHub Copilot CLI)

The repository also ships Copilot CLI plugin manifests, so the same
`visualisation` plugin can be installed in the Copilot CLI. From the repository
root:

```powershell
copilot plugin marketplace add .
copilot plugin install visualisation@ai-tools
```

The plugin loads live from the working tree, so local edits take effect on the
next Copilot session. The Copilot manifests live at
[`.github/plugin/marketplace.json`](.github/plugin/marketplace.json) (marketplace)
and [`plugins/visualisation/plugin.json`](plugins/visualisation/plugin.json)
(plugin), and reuse the same `skills/` directory as the Codex package.

## Adding another plugin

Use the same package shape as `visualisation`:

```text
plugins/<plugin-name>/
├── .codex-plugin/plugin.json   # Codex manifest
├── plugin.json                 # Copilot CLI manifest
└── skills/<skill-name>/SKILL.md
```

The plugin folder and both `plugin.json` `name` values must use the same normalized
identifier. Register the plugin in both marketplaces:

- **Codex** — add an entry to `.agents/plugins/marketplace.json` with
  `source.source: "local"`, `source.path: "./plugins/<plugin-name>"`, an
  installation policy, an authentication policy, and a category.
- **Copilot CLI** — add an entry to `.github/plugin/marketplace.json`'s `plugins`
  array: `{ "name": "<plugin-name>", "source": "plugins/<plugin-name>", "description": "..." }`.

Keep marketplace paths relative to the repository root. Validate every new package
with the Codex plugin validator before publishing it.

## Validation

Run the utility's self-test on Windows:

```powershell
dotnet run .\tools\AgentAwake.cs -- --self-test
```

For plugin work, validate both the plugin manifest and each skill's front matter with
the Codex plugin and skill validators. The current `visualisation` package has passed
both validators.
