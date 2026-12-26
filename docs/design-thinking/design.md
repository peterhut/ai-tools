# Design thinking design

Design for [issue #97](https://github.com/peterhut/ai-tools/issues/97), built from the [sources and first-version scope](sources.md).
See the [skill](../../plugins/core/skills/design-thinking/SKILL.md) and [evaluation](../../evals/design-thinking/README.md).

## Decisions

- **A discoverable Core skill.** Someone can use it without a tracker, a repository or any other plugin. It ships in Core `0.11.0`, next to the other shared skills.
- **The current uncertainty chooses the exercise.** The entrypoint states the outcome and the three spaces. A session can use one exercise and stop. It keeps no coaching state, exit gates or required artifacts.
- **It contributes as well as asks.** HVE Core's coach avoids direct answers. Ours offers a reading the person can correct, and gives a provisional result when they want one.
- **The origin of evidence stays visible.** Claims are observed, reported, assumed or generated. Simulated people supply hypotheses.
- **One tested page.** The assumption map is a finished template that takes JSON, because its interactions need to work every time. Other pages follow a short contract. The page has no dependencies and makes no network requests.
- **The person's changes come back as text.** The summary marks what they moved, edited, added or removed, so an untouched suggestion is not mistaken for their judgment. It works on any host that accepts a paste.

## Working with refine

`refine` points to the skill from its [discovery guidance](../../plugins/analysis/skills/refine/references/discovery-and-decisions.md), which it reads when the need is unclear. It loads `design-thinking` through the host if exploring further would help, then decides what to commit to. Routine refinement skips that guidance.

Analysis carries no copy. Its existing discovery questions are the fallback without Core, in line with the rule to [discover optional shared skills through the host](../adaptive-implementation/dependencies.md#keeping-standalone-copies-in-sync). Analysis `0.14.0` contains this pointer.

`implement` has no pointer. When delivery contradicts the framing, the question goes back to refinement.

## Coverage of the nine methods

Checked against HVE Core at [9568b52](https://github.com/microsoft/hve-core/tree/9568b52ea42d65d97e4e37cf90b2054b110c4f6c/plugins/planning/skills/design-thinking/references/methods). Exercise names refer to [exercises.md](../../plugins/core/skills/design-thinking/references/exercises.md).

| Method | Direct help | Another capability | Deferred or left out |
| --- | --- | --- | --- |
| 1 Scope Conversations | Scope the request: last incident, why now, who else is affected | `refine` settles scope and authority | Stakeholder maps, influence tiers |
| 2 Design Research | Learn from people: existing traces, whom to ask, questions about past behaviour | `research` weighs published evidence. People hold the conversations. | Research plans, field study protocols |
| 3 Input Synthesis | Make sense of findings: independent sources, contradictions, need statement, how might we | `investigate` explains a specific discrepancy | Five-dimension validation gate |
| 4 Brainstorming | Generate distinct alternatives, including no change | `codebase-design` compares technical structures | Idea quotas, group facilitation |
| 5 User Concepts | Make a concept understandable, then list what must be true for it to work | | Concept images, silent review sessions |
| 6 Low-Fidelity Prototypes | Try a rough prototype, one assumption at a time. Assumption map or a rough clickable page. | | Three to five variations of every concept |
| 7 High-Fidelity Prototypes | Prove what a rough version cannot: name what needs real data, load or setting | `implement` builds it, `codebase-design` shapes it | Specification artifacts |
| 8 User Testing | Test with users: realistic tasks, behaviour first, depth of the finding decides where to go | People run the sessions | Session scripts, statistical analysis |
| 9 Iteration at Scale | Learn from rollout: starting point, reversible start, signals that reopen the decision | `implement` delivers and existing operations own monitoring | Change management, training plans, review cadences |

All nine have an exercise. The Implementation space is the thinnest on purpose. The skill helps decide what a prototype or rollout must show, and delivery stays with the skills that own it.

Also left out are the learning curriculum, industry packs, board and slide exports, and human workshop preparation. Workshop agendas and live facilitation remain deferred until someone needs them. [Rastian](https://github.com/rastian/design-thinking-skills) is the place to start.

## Answers to the questions in #97

- **Fit with existing skills.** `refine` already challenged a requested solution and compared outcomes. The gaps were synthesis of findings, concept and prototype exercises, a way to interpret failed tests and anything interactive.
- **A sufficient handoff.** Evidence with its origin, alternatives, constraints, remaining uncertainty, and the next test with the result that would change the decision. `refine` adds acceptance criteria when it commits to a change.
- **Movement between spaces.** Findings from a test can reopen the alternatives or the problem. The exercise table says which.
- **Overhead.** A clear dependency bump and an agreed label change did not trigger the skill in our trials. An ambiguous request took one to three more tool calls than without it.

No follow-up issue is proposed. The evaluation lists what remains untested.

## Attribution

The text and page are our own. The methods follow HVE Core (MIT). The map's canvas-and-export approach follows [Kopfwelt at f672a55](https://github.com/kopfwelt/skills/tree/f672a55b1011f23c9319f07b6ed6c65a3e707dbb/skills/facilitation/design-thinking-methods). No files or passages are copied, so nothing needs synchronising.
