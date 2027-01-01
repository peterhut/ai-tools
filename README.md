# AI Tools

Small tools and Codex plugins for working with coding agents.

This repository currently contains:

- `AgentAwake`, a Windows utility that keeps the computer awake while Codex or OpenCode is active.
- A repo-local plugin marketplace for both Codex and the GitHub Copilot CLI.
- [Seven plugins](#plugin-marketplaces) for analysis, development, review and shared work.

## Repository layout

```text
.
├── .agents/plugins/marketplace.json       # Repo-local Codex marketplace
├── .github/plugin/marketplace.json         # Repo-local Copilot CLI marketplace
├── plugins/
│   ├── analysis/                           # Refine changes and diagnose failures
│   ├── development/                        # Implement and verify changes
│   ├── review/                             # Assess decisions and tradeoffs
│   ├── core/                               # Coordinate work and share context
│   ├── knowledge/                          # Scout, research, curate and present
│   ├── improvement/                        # Run retrospectives
│   └── visualisation/                      # Explore architecture
├── tools/AgentAwake.cs                     # File-based .NET utility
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

## Plugin marketplaces

[Codex](.agents/plugins/marketplace.json), [GitHub Copilot CLI](.github/plugin/marketplace.json) and [Claude Code](.claude-plugin/marketplace.json)
publish the same seven plugins. Choose the contribution you want to make and
add the shared capabilities you need. A person can switch roles, even within
one incident.

### Role-oriented plugins

| Plugin | Skills | Contribution |
| --- | --- | --- |
| [analysis](#analysis) | `refine`, `domain-modeling`, `investigate` | Clarify requirements or explain unexpected behaviour |
| [development](#development) | `design`, `implement`, `codebase-design` | Design, implement, verify and deliver a change |
| [review](#review) | `review`, `code-review`, `architecture-review`, `assess-maintainability` | Understand and judge a change, a design or a codebase |
| Operations (planned) | No package yet | Verify releases, diagnose incidents and confirm recovery |

### Shared capabilities

| Plugin | Skill | Who uses it and when |
| --- | --- | --- |
| [core](#core) | `coordinate`, `council`, `design-thinking`, `explain`, `grilling`, `handoff`, `pr-context`, `work-item-context`, `writing-for-agents` | Explore needs, explain changes, prepare PRs, deliberate and resume across sessions |
| [knowledge](#knowledge) | `scout` | Analysis and Operations spot changes worth investigating |
| [knowledge](#knowledge) | `research` | Any role weighs evidence for a decision |
| [knowledge](#knowledge) | `curate` | Any role maintains guidance for the next reader |
| [knowledge](#knowledge) | `functional-specification`, `high-level-design`, `assurance-assessment` | Any role generates a document that a reviewer can check |
| [improvement](#improvement) | `evaluate-skill`, `retro` | Evaluate a skill or learn from completed work |
| [visualisation](#visualisation) | `architecture-views` | Analysis, Development, Review and Operations inspect structure and changes |

Install Improvement independently to learn from a session, a delivery or
several deliveries. Ask for a sprint retrospective to review earlier
improvements against later work.

Separate packages let a team install Knowledge alone or add Review to an
existing workflow. The split adds installation steps for a full workflow and
more manifests and bundled references to maintain.

### Install plugins

From the repository root, add the marketplace and install the plugins you need.
For example, to refine and implement a tracked change, run these commands in Codex.

```sh
codex plugin marketplace add .
codex plugin add analysis@ai-tools
codex plugin add development@ai-tools
codex plugin add core@ai-tools
```

For Copilot CLI, run the equivalent commands.

```sh
copilot plugin marketplace add .
copilot plugin install analysis@ai-tools
copilot plugin install development@ai-tools
copilot plugin install core@ai-tools
```

For Claude Code, run the same steps with `claude`.

```sh
claude plugin marketplace add .
claude plugin install analysis@ai-tools
claude plugin install development@ai-tools
claude plugin install core@ai-tools
```

Start a new session after installation. Install Core separately for tracked work.
You also need tracker access and permission for any writes.

### Use the plugins in other repositories

Installing from this checkout keeps the plugins local to it. To give another repository all 28 skills in Claude Code, Codex and Copilot from committed files, use [APM](https://microsoft.github.io/apm/). Add this `apm.yml` to the consumer repository and run `apm install`:

```yaml
name: my-project
version: 0.1.0
targets: [claude, codex, copilot]
dependencies:
  apm:
    - git: https://github.com/peterhut/ai-tools
      path: plugins/analysis
      skills: ["*"]
    - git: https://github.com/peterhut/ai-tools
      path: plugins/development
      skills: ["*"]
    - git: https://github.com/peterhut/ai-tools
      path: plugins/review
      skills: ["*"]
    - git: https://github.com/peterhut/ai-tools
      path: plugins/core
      skills: ["*"]
    - git: https://github.com/peterhut/ai-tools
      path: plugins/knowledge
      skills: ["*"]
    - git: https://github.com/peterhut/ai-tools
      path: plugins/improvement
      skills: ["*"]
    - git: https://github.com/peterhut/ai-tools
      path: plugins/visualisation
      skills: ["*"]
```

`skills: ["*"]` makes APM write each plugin's skills as plain files in `.claude/skills/` and `.agents/skills/`. Without it, APM installs Claude Code and Copilot plugin folders natively, which are reported not to load in non-interactive runs and in Copilot CLI 1.0.106. Commit `apm.yml`, `apm.lock.yaml`, `.agents/`, `.claude/` and the ignore files APM updates. `apm_modules/` is downloaded by APM and gitignored. Six skills run only when asked: `council`, `grilling`, `handoff`, `design`, `implement` and `code-review`. Each harness reads that policy from the skill: `disable-model-invocation: true` for Claude Code and Copilot, and `agents/openai.yaml` for Codex.

#### Restore the links in every checkout

Many installed skills link to files in the gitignored `apm_modules/`, so those links are broken in every fresh clone, new worktree and cloud checkout until you run this in it:

```sh
apm install --frozen
```

The command is the same on Windows. It takes several seconds and is safe to repeat. Run it again after pulling a changed `apm.lock.yaml`. The skills themselves are committed, so a session that is already open only needs the command, not a restart.

To automate this, commit the two hook files below. They run the install when a session starts, before the agent's first request, in worktrees and clones alike. If `apm` is missing or the install fails, the session continues and shows a hook error. A Git `post-checkout` hook is not a substitute, because Claude Code and Codex create their worktrees with Git hooks turned off.

**Claude Code and Copilot CLI** both read `.claude/settings.json` ([Claude Code hooks](https://code.claude.com/docs/en/hooks#sessionstart), [Copilot hooks](https://docs.github.com/en/copilot/reference/hooks-reference)):

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "startup",
        "hooks": [
          {
            "type": "command",
            "command": "apm install --frozen || exit 2",
            "powershell": "apm install --frozen; if (-not $?) { exit 2 }",
            "timeout": 120
          }
        ]
      }
    ]
  }
}
```

Each user must trust the folder first. Copilot can ask again for each worktree, unless a parent folder is trusted. On Windows, Copilot uses the `powershell` line, and Claude Code uses `command`, which needs Git for Windows.

**Codex** reads `.codex/hooks.json` ([Codex hooks](https://learn.chatgpt.com/docs/hooks)). The output is discarded because Codex would mistake it for invalid JSON; errors still count as a failed hook:

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "startup",
        "hooks": [
          {
            "type": "command",
            "command": "apm install --frozen >/dev/null",
            "commandWindows": "apm install --frozen | Out-Null",
            "timeout": 120
          }
        ]
      }
    ]
  }
}
```

Each user must trust the project, then approve the hook with `/hooks` in the main checkout. Its worktrees share that approval until the hook changes. Until then Codex skips it, without a warning in `codex exec`. The Codex app can instead run `apm install --frozen` as the setup script of a [local environment](https://learn.chatgpt.com/docs/environments/local-environment), which you create in its settings and can commit.

**T3 Code** sessions run these hooks too. Codex needs the same approval, and Copilot needs [**Full access** or a trusted repository folder](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-copilot.md). To install without depending on hooks, commit this `t3.json` ([T3 Code project actions](https://github.com/pingdotgg/t3code/blob/main/docs/user/t3-json.md)) and import the action once per machine from the project's actions menu, under **From t3.json**:

```json
{
  "$schema": "https://t3.codes/schema/t3.json",
  "scripts": [
    {
      "name": "Install APM skills",
      "command": "apm install --frozen",
      "icon": "configure",
      "runOnWorktreeCreate": true,
      "async": true
    }
  ]
}
```

It runs beside the agent, so links can stay broken for the first few seconds. A failure marks the setup step as failed and the thread continues. With `"async": false` the agent waits, but a failed install stops the thread. A project has one action for new worktrees, so add the command to an existing one if needed. T3 Code skips the action when an agent without **Full access** creates the worktree.

#### Cloud agents

Each cloud setup step must run the same command. For the GitHub Copilot cloud agent, add `.github/workflows/copilot-setup-steps.yml` to the consumer repository:

```yaml
name: Copilot Setup Steps
on: workflow_dispatch
jobs:
  copilot-setup-steps:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v4
      - uses: microsoft/apm-action@v1
        with:
          setup-only: 'true'
          apm-version: '1.0.2'
      - run: apm install --frozen
```

For Claude Code on the web and Codex cloud, put this in the environment's setup script:

```sh
curl -sSL https://aka.ms/apm-unix | sh -s -- --prefix "$HOME/.local"
export PATH="$HOME/.local/bin:$PATH"
apm install --frozen
```

`peterhut/ai-tools` is a public repository, so these steps need no token for the plugins. A consumer's private packages need their own credentials.

### Upgrade from the four-plugin marketplace

This is a clean break. There are no aliases. Update saved prompts using the
table and keep the host prefix (`$` for Codex or `/` for Copilot).

| Previous invocation | Replacement |
| --- | --- |
| `engineering-workflow:adaptive-refinement` or `analysis:adaptive-refinement` | `analysis:refine` |
| `engineering-workflow:adaptive-implementation` or `development:adaptive-implementation` | `development:implement` |
| `engineering-workflow:lifecycle-retro` or `improvement:lifecycle-retro` | `improvement:retro session` for handovers or `improvement:retro delivery` for one outcome |
| `architecture:assess-maintainability` | `review:assess-maintainability` |
| `architecture:why-review` or `review:why-review` | `review:review` |
| `architecture:council` or `review:council` | `review:architecture-review` for one reviewer's design assessment, `core:council` for independent deliberation |
| `core:scout` | `knowledge:scout` |
| `core:research` | `knowledge:research` |
| `core:curate` | `knowledge:curate` |

For a local marketplace, remove the installed packages while the old checkout
is still available. Skip packages you never installed. Copilot requires removing
even unchanged Visualisation before you can unregister the marketplace.
Then run the second block for your host from the **updated repository root**.
The examples restore the full set. Omit any packages you no longer need.

#### Codex upgrade

```sh
for plugin in architecture engineering-workflow core visualisation; do
  codex plugin remove "$plugin@ai-tools"
done
codex plugin marketplace remove ai-tools
```

```sh
codex plugin marketplace add .
for plugin in analysis development review core knowledge improvement visualisation; do
  codex plugin add "$plugin@ai-tools"
done
codex plugin list --marketplace ai-tools
```

#### Copilot CLI upgrade

```sh
for plugin in architecture engineering-workflow core visualisation; do
  copilot plugin uninstall "$plugin@ai-tools"
done
copilot plugin marketplace remove ai-tools
```

```sh
copilot plugin marketplace add .
for plugin in analysis development review core knowledge improvement visualisation; do
  copilot plugin install "$plugin@ai-tools"
done
copilot plugin list
```

Start a fresh session. Check the skill picker for the replacements and confirm
that `architecture` and `engineering-workflow` are gone. The names
`core:work-item-context` and `visualisation:architecture-views` stay the same.

### Working across roles

#### Walkthrough and gaps

1. **Analysis:** use `$analysis:refine` in Codex or
   `/analysis:refine` in Copilot. With a governing item,
   `work-item-context` loads scope and decisions; record authorized agreed intent,
   acceptance criteria and open decisions. Research and visualisation can help
   investigate, but do not decide for the owner.
2. **Development to PR:** use `design` to agree on the approach and where to
   execute it, or give a well-scoped item directly to `implement`. Implementation
   carries those decisions forward, designs and slices what is left, and verifies and
   reviews the integrated change. Link evidence and a handoff to the item when authorized;
   deliver the agreed PR with `pr-context`, so a developer can judge it on GitHub,
   and capture useful lessons.
3. **Independent Review:** read the PR itself, or ask `review` for help in a fresh
   session. It reads the requirements and the change before the implementer's
   rationale, then follows your questions. Use `architecture-review` when a design's
   cost is in question, and `council` when that stays contested. Disclose missing evidence rather than
   treating the prior session's account as independent verification.
4. **Operate:** use Analysis's `investigate` to explain an observed incident
   and Research to weigh recovery options. Work-item context can recover
   earlier decisions. Hand off evidence and recovery status under the
   applicable permissions. Incident recovery remains untested.

[Installed-host smoke tests](docs/plugin-smoke-tests.md) cover standalone use,
fixture-based handoff, fresh-session review and upgrades on both hosts.
The full lifecycle walkthrough remains untested. Deliver has integrated
verification and PR handoff but no dedicated
release-readiness or deployment verification skill. Operate lacks dedicated
incident triage, recovery and post-release checks. The existing
[workflow scenarios](docs/knowledge-and-exploration/workflow-evaluation.md)
and [retro examples](docs/engineering-retro/examples.md) cover narrower cases.

#### Dependencies

- Analysis bundles handover guidance. A planning council needs Core. Development bundles
  code review and retrospective guidance. Install Review or Improvement to invoke
  those skills independently. See [dependency maintenance](docs/adaptive-implementation/dependencies.md).
- For tracked work, workflows can use Core's `work-item-context`. When it is
  missing, disclose the gap and work from available evidence. One-off Scout
  and standalone Research need no tracker. Knowledge includes the Capture
  reference for recording reusable findings.
- Council needs independent reviewer contexts. Parallel implementation needs
  isolated checkouts. If Research or Visualisation is unavailable, use accessible
  sources or describe the structure in prose and state the evidence gaps.
- Domain modeling, technical design and skill-authoring guidance are
  bundled references. Dedicated impact analysis and authoring skills remain
  future work. Retro accepts conversation and work-item evidence,
  but its guidance focuses on engineering and skill improvement.

### `knowledge`

Use [`scout`](plugins/knowledge/skills/scout/SKILL.md) to spot developments that
matter to a team, domain or enterprise. Ask `$knowledge:scout` in Codex or
`/knowledge:scout` in Copilot for a one-off scan or supply the unit's recurring
work item to compare against previous findings. The caller schedules runs
and decides which questions to pursue.
See the [Scout evaluation](docs/knowledge-and-exploration/scout-evaluation.md).

Use [`research`](plugins/knowledge/skills/research/SKILL.md) to weigh existing evidence
for a decision. For example, ask `$knowledge:research` in Codex or `/knowledge:research` in
Copilot whether a service entering preview changes a previous recommendation.
Research can work standalone or with a tracked question. It proposes tests when
evidence runs out and uses [Capture](plugins/knowledge/references/capture.md) for
checkpoints and reusable reports. Publishing requires explicit authorization.
See the [Research evaluation](docs/knowledge-and-exploration/research-evaluation.md).

Use [`curate`](plugins/knowledge/skills/curate/SKILL.md) to review a finding or a
collection. For example, ask `$knowledge:curate` in Codex or `/knowledge:curate` in Copilot
to check which guidance a new release affects. Curate preserves the original
evidence and distinguishes factual errors from changes in applicability.
See the [Curate evaluation](docs/knowledge-and-exploration/curate-evaluation.md).

Three skills generate a document about a system as it is now, for a reader who has to judge it.

| Ask for | Skill |
| --- | --- |
| What it does, for a product owner | [`functional-specification`](plugins/knowledge/skills/functional-specification/SKILL.md) |
| How it is built and why, for engineers and architects | [`high-level-design`](plugins/knowledge/skills/high-level-design/SKILL.md) |
| What you can rely on, delegate or change, for a repository or one stated use | [`assurance-assessment`](plugins/knowledge/skills/assurance-assessment/SKILL.md) |

- `Generate an HLD of the import service.`
- `Is it safe to rely on the export to move my data?`

Each document opens with the exceptions that matter and traces its claims to sources at one revision. It can miss things, so have a consequential one checked. The skills share a [guide](plugins/knowledge/references/stakeholder-views/guide.md) and [viewpoints](plugins/knowledge/references/stakeholder-views/viewpoints.md). Use `explain` to understand something step by step, `architecture-views` to explore a structure and `design` to work out a new approach. See the [evaluation](evals/stakeholder-views/README.md).

### `core`

Invoke [grilling](plugins/core/references/grilling/SKILL.md) explicitly with
`$core:grilling` in Codex or `/core:grilling` in Copilot to stress-test a plan.
It asks independent questions together, recommends answers and waits for your
decisions before asking follow-ups. Refinement and implementation carry their
own copies for unresolved choices and can run without Core.

Use [`design-thinking`](plugins/core/skills/design-thinking/SKILL.md) when a
request names a solution and the need behind it is unclear. Describe the
request, or ask with `$core:design-thinking` in Codex or `/core:design-thinking`
in Copilot. It helps you compare different responses and choose a cheap test.
Ask for an assumption map to rearrange the beliefs in your browser, pick one to
test and paste the summary back. Refinement can use the skill when Core is
installed and still decides what to commit to.
See the [design and coverage](docs/design-thinking/design.md) and
[evaluation](evals/design-thinking/README.md).

Invoke [handoff](plugins/core/skills/handoff/SKILL.md) explicitly with
`$core:handoff` in Codex or `/core:handoff` in Copilot. Say who will resume
the work and where to leave the redacted summary. Choose a copyable response,
an accessible file or an authorized work-item checkpoint.

Core also supports coordination and continuity across roles and sessions.
Use [`coordinate`](plugins/core/skills/coordinate/SKILL.md) to arrange dependent
work, adapt delegation, check evidence or recover an interrupted handoff.
Invoke `$core:coordinate` in Codex or `/core:coordinate` in Copilot, with or
without a tracker. Implementation can use it for slices and recovery.
Refinement pilots it for investigations across owners or items.
Both keep their own decisions and review steps and can run without Core.
See the [coordination scenarios and comparison](docs/coordinate/scenarios.md).

Use [`writing-for-agents`](plugins/core/references/writing-for-agents/SKILL.md)
when creating or editing skills, `AGENTS.md`, `CLAUDE.md`, or other documents
agents consume. Core makes it available for implicit invocation in Codex and
Copilot. Refinement and retro retain synchronized local
references when Core is unavailable.

Use [`work-item-context`](plugins/core/skills/work-item-context/SKILL.md) for work
tied to a GitHub issue or Azure DevOps work item. It loads current scope and
decisions, refreshes them before consequential actions, and records authorized
checkpoints so another session can resume. It preserves human judgment when
workflow state and requirements conflict.

Use [`pr-context`](plugins/core/skills/pr-context/SKILL.md) to open, refresh or
resume a pull request. Ask “prepare this branch for review”, or invoke
`$core:pr-context` in Codex or `/core:pr-context` in Copilot. It keeps each check
beside the commit it ran on, preserves edits other people made to the description
and can brief a reviewer without the author's rationale. Its
[GitHub guide](plugins/core/skills/pr-context/references/github.md) covers PR
artifacts, a preview feature. Other hosts are untested.

Use [`explain`](plugins/core/skills/explain/SKILL.md) to understand a concept,
decision, process, codebase or change at your own pace. Ask “walk me through this
PR”, or invoke `$core:explain` in Codex or `/core:explain` in Copilot. It picks the
simplest helpful form, usually narrative, a table or a static picture, and marks what
is inferred. An explanation does not count as a review.

Invoke [`council`](plugins/core/skills/council/SKILL.md) explicitly with
`$core:council` in Codex or `/core:council` in Copilot when a consequential question
deserves several independent positions. Supply the question, what a good answer must
satisfy, the evidence, a budget and who decides. It needs separate subagents. When the
host has none, it says so and offers a single assessment instead.

- `Use $core:council to decide whether our meetup should move to a paid venue. I decide.`
- `Use $core:council on this design. Limit it to 20 minutes, two model families if available.`

The [source guide](plugins/core/skills/council/references/sources.md) lists its
precedents and their limits. [ADR 0010](docs/adr/0010-separate-architecture-review-from-council.md)
explains the split from architecture review.

Install with `codex plugin add core@ai-tools` or
`copilot plugin install core@ai-tools` after adding this marketplace, then start a
new session. Coordinate, design thinking, explain, PR context and work item context support automatic discovery. Invoke work item context with
`$core:work-item-context` in Codex or `/core:work-item-context` in Copilot.
Repository setup uses `docs/agents/issue-tracker.md`; see the
[configuration examples](plugins/core/skills/work-item-context/references/configuration.md).
Installation does not create tracker configuration or authorize tracker writes.

Refinement, implementation, and retro can use this
separately installed skill for tracked work. They report missing Core access
and can continue standalone. See the [design](docs/work-item-context/design.md),
[validation scenarios](docs/work-item-context/scenarios.md), and
[host limitations](plugins/core/skills/work-item-context/references/hosts.md),
including the documented M365 import path and its connector requirements.

### `analysis`

[Domain modeling](plugins/analysis/skills/domain-modeling/SKILL.md) can activate
when you clarify terminology, edit a glossary or record an ADR. Invoke it with
`$analysis:domain-modeling` in Codex or `/analysis:domain-modeling` in Copilot.
Refinement and design can record agreed terms and qualifying decisions as they
arise when writes are authorized. Implementation reads these records and leaves them
unchanged unless your request asks for the edit. Discussion stays in chat. Replacements
link forward from the original ADR so its rationale remains available.
Using established vocabulary alone needs no modeling session.

Invoke [`refine`](plugins/analysis/skills/refine/SKILL.md)
to investigate a proposed change, clarify decisions with the responsible people,
or resume refinement across roles. Use it with a GitHub or Azure Boards work item
or directly from a conversation. It can hand off agreed requirements to developer
design while recording decisions that still need attention.

Use `$analysis:refine` in Codex or
`/analysis:refine` in Copilot.
See the [design](docs/adaptive-refinement/design.md),
[validation scenarios](docs/adaptive-refinement/scenarios.md),
[outcome evaluation](evals/refine/README.md), and
[Microsoft 365 and Teams assessment](docs/adaptive-refinement/host-compatibility.md).

Use [`investigate`](plugins/analysis/skills/investigate/SKILL.md) to explain
a failure, from a local bug to an incident. Invoke `$analysis:investigate`
in Codex or `/analysis:investigate` in Copilot. For a choice between options,
use read-only [research](plugins/knowledge/skills/research/SKILL.md).
See the [investigation replay cases](docs/investigation/scenarios.md).

### `development`

[Codebase design](plugins/development/references/codebase-design/SKILL.md)
can activate when you design a module interface, deepen a cluster of modules
or choose a test seam. Use `$development:codebase-design` in Codex or
`/development:codebase-design` in Copilot to request it directly.
Use Review’s `assess-maintainability` to decide where maintenance matters
most and `architecture-review` to assess a design's tradeoffs.

Invoke [`design`](plugins/development/skills/design/SKILL.md) with
`$development:design` in Codex or `/development:design` in Copilot to work out a
technical approach with an agent. It reads existing decisions and code first, asks
only about choices that are still open, records what you agree and recommends where
to execute the work. When precedent settles the design, expect one short
confirmation. It does not start implementing until you ask.

Invoke [`implement`](plugins/development/skills/implement/SKILL.md)
to deliver an engineering change from an idea, issue, or existing spec. It needs no
design session first and can run unattended.
The coordinator chooses the approach, sequence and supporting capabilities.
It preserves agreed decisions. When a consequential choice is open and not delegated
to it, such as what happens to existing users of a renamed command, it asks before the
edits that depend on the answer and continues with independent work. It also asks before
going against an ADR, even when the design is delegated, unless you already chose that
approach. It writes no glossary terms or ADRs of its own. When the code no longer matches
a record, the PR says so and you can update it with `design`. It prepares the PR so a
developer can judge it there, using Core's `pr-context` and `explain` when installed. For reproducible defects, observe the failure before fixing it
and verify the original symptom afterwards. Readiness requires evidence on
the integrated revision, including non-default checks and independent
specification and standards review.

Research open questions and diagnose observed discrepancies from evidence.
Analysis’s `investigate` is optional. See the [adoption checks](evals/implement/adoption/README.md).
Use `$development:implement` in Codex or
`/development:implement` in Copilot.
See the [design and escalation trials](evals/design/README.md),
[workflow scenarios](docs/adaptive-implementation/scenarios.md) and
[dependency instructions](docs/adaptive-implementation/dependencies.md).

### `improvement`

Use [`evaluate-skill`](plugins/improvement/skills/evaluate-skill/SKILL.md) to design a comparison,
regrade saved answers or run authorized Vally trials before adopting, changing or retiring a skill.
The [Investigate suite](evals/investigate/README.md) shows how to stage a skill, check graders
offline and review complete answers alongside activation evidence.

Use [`retro`](plugins/improvement/skills/retro/SKILL.md) by name or describe
what you want to learn. Use the qualified name if another installed skill
is also called retro.

- `$improvement:retro session` captures a useful observation while work
  continues. Handoff carries the next steps. Routine transfers stay quiet.
- `$improvement:retro delivery` reviews one outcome at its agreed boundary,
  even across several PRs. Ask for a supplement when later feedback arrives.
- `$improvement:retro factory` or “Prepare our sprint retrospective for
  issues 12–18” compares internal deliveries and the effects of earlier
  changes. Use Scout for outside developments.

Existing Micro-retro and Lifecycle retro records remain useful. Analysis
and Development bundle the modes they use. Standalone requests default to
read-only. Grant comment permission for the destination to publish findings.
Applying lessons and filing issues require separate requests.

After adding the marketplace, install with
`codex plugin add improvement@ai-tools` or
`copilot plugin install improvement@ai-tools`. Start a new session.
In Copilot replace the Codex prefix `$` with `/`, as in `/improvement:retro factory`.
See the [examples and pilot results](docs/engineering-retro/examples.md).
The ADRs explain [lesson promotion](docs/adr/0002-separate-retrospectives-from-lesson-promotion.md)
and [retrospective ownership](docs/adr/0009-own-retrospective-guidance.md).

### `review`

| You want to | Use |
| --- | --- |
| Understand a change and decide on it | `review` |
| Check it against the spec and repository standards, also unattended | `code-review` |
| Judge whether a design earns its cost | `architecture-review` |
| Find where the codebase is getting harder to change | `assess-maintainability` |

Ask [`review`](plugins/review/skills/review/SKILL.md) to help you with a PR, branch,
commit range or local changes, with or without a description. It reads the
requirements and the code first, then compares its findings with the author's
account. You get confirmed problems, a few design forks and the places worth reading
yourself. Then ask anything, in any order.

- `Use $review:review to help me review this PR.`
- `Use $review:review on this branch against main. What happens to callers that override the default?`
- `Use $review:review on my working-tree changes. Which assumptions need justification?`

In Copilot use `/review:review`. Codex and Copilot each have a built-in `/review`
command, which is a different feature. `review` replaces `why-review`. Its
[research reference](plugins/review/skills/review/references/research.md) covers the
method and its limits. See the [glossary](docs/review/GLOSSARY.md) for the review
vocabulary and the [evaluation](evals/pr-review/README.md) for what was tested.

Invoke [code-review](plugins/review/skills/code-review/SKILL.md) explicitly
with `$review:code-review` in Codex or `/review:code-review` in Copilot for a
PR, branch, commit range or working tree. Supply the spec and base when known.
It reports specification and repository standards findings separately.
It also points out unclear domain terms and lasting choices whose reasons are not
recorded, as advice that need not hold up delivery.

[`architecture-review`](plugins/review/skills/architecture-review/SKILL.md) assesses
a proposal or an implementation with one reviewer. It compares credible alternatives
in concrete situations, says what would change its mind and drafts an ADR only when
the decision earns one. Its [sources](plugins/review/skills/architecture-review/references/sources.md)
include ATAM.

- `Use $review:architecture-review on this proposal for a durable retry queue.`
- `Use $review:architecture-review on this branch against main, focusing on recovery and simplicity.`

All four stay read-only. Publishing comments needs separate authorization.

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

Install from the repo-local marketplace with `codex plugin add review@ai-tools`
or `copilot plugin install review@ai-tools`.

`assess-maintainability` uses ordinary repository tools and existing checks;
it requires no analysis service and does not apply refactors or create issues.
Assessment output stays in the conversation unless a saved artifact is requested.

The skill uses information hiding and evolutionary coupling as its research
foundation, with CodeScene-inspired hotspot and trend interpretation. Its
[signal guide](plugins/review/skills/assess-maintainability/references/signals.md)
separates activity, structural concerns, and evidence of worsening. Available
CodeScene results are optional inputs; the skill does not invent Code Health scores.

A PowerShell 7 [history collector](plugins/review/skills/assess-maintainability/scripts/Get-MaintainabilityHistory.ps1)
produces JSON with change frequency, co-change counts, directional proportions,
and declared filters. See the [history guide](plugins/review/skills/assess-maintainability/references/history.md)
for invocation and limitations. Run its dependency-free integration checks with:

```powershell
pwsh -NoProfile -File plugins/review/skills/assess-maintainability/scripts/Test-MaintainabilityHistory.ps1
```

The assessment is experimental. Maintainer adjudication is required before claiming usefulness.

### `visualisation`

The plugin is at [`plugins/visualisation`](plugins/visualisation) and its manifest is
[`plugin.json`](plugins/visualisation/.codex-plugin/plugin.json). It packages the
`architecture-views` skill.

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
The report distinguishes automated checks from visual approval and remains `visual inspection pending` after successful checks. It fails on exact post-layout node overlap, label collisions or unavailable label geometry, viewport overflow, invalid endpoints, mismatched taxi direction, and straight-edge obstruction; sub-8-pixel node clearance and sub-4-pixel label clearance are warnings. Cytoscape taxi bends are not exposed, so orthogonal segment obstruction, corridor, border-run, and route-rhythm checks remain explicitly pending visual inspection.

Inspect each exact export and its 960-pixel-wide display preview; use `--display-width` to match another destination.

A run has a 120-second ceiling. Set `ARCHITECTURE_PLAYWRIGHT_MODULE` to an installed Playwright entry module and `ARCHITECTURE_CHROMIUM_PATH` to an existing Chromium executable when normal package/browser discovery is unavailable.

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
├── .claude-plugin/plugin.json  # Claude Code manifest
├── .codex-plugin/plugin.json   # Codex manifest
├── plugin.json                 # Copilot CLI manifest
└── skills/<skill-name>/SKILL.md
```

The plugin folder and all `name` values must use the same normalized identifier.
Keep the three manifests at the same version, and the plugin check enforces it.
Register the plugin in all three marketplaces:

- **Codex** — add an entry to `.agents/plugins/marketplace.json` with
  `source.source: "local"`, `source.path: "./plugins/<plugin-name>"`, an
  installation policy, an authentication policy, and a category.
- **Copilot CLI** — add an entry to `.github/plugin/marketplace.json`'s `plugins`
  array: `{ "name": "<plugin-name>", "source": "plugins/<plugin-name>", "description": "..." }`.
- **Claude Code** — add an entry to `.claude-plugin/marketplace.json`'s `plugins`
  array: `{ "name": "<plugin-name>", "source": "./plugins/<plugin-name>", "description": "..." }`.

Keep marketplace paths relative to the repository root. Run the plugin check below
before publishing a new package.

## Validation

Run the utility's self-test on Windows:

```powershell
dotnet run .\tools\AgentAwake.cs -- --self-test
```

For plugin work, check manifests, skill front matter, marketplaces and bundled
copies (needs PyYAML):

```sh
python3 tools/check-plugins.py
```

Add `--base origin/main` to committed work to check release versions too, as CI does.
