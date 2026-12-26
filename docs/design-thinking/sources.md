# Design thinking

These are the references and scope behind Core's [`design-thinking` skill](../../plugins/core/skills/design-thinking/SKILL.md), from [issue #97](https://github.com/peterhut/ai-tools/issues/97). The [design](design.md) records what we adopted, method by method. The purpose is to help people understand a need, consider genuinely different responses and find a cheap way to test an assumption. The familiar name also makes the skill easier to find outside product development.

## Primary implementation reference

Microsoft’s [HVE Core Design Thinking](https://microsoft.github.io/hve-core/docs/design-thinking/) is the primary implementation reference. Its [rationale](https://microsoft.github.io/hve-core/docs/design-thinking/why-design-thinking/) informs how we coach the user, move between three overlapping spaces and carry evidence into engineering decisions.

When designing or reviewing the skill, use HVE Core’s nine methods to check coverage. For each method, consider what the skill can help with directly, where another capability takes over and what we deliberately defer.

| Space | HVE Core methods | Coverage question |
| --- | --- | --- |
| Problem | Scope Conversations, Design Research, Input Synthesis | Can we identify who is affected, what they experience and which assumptions still lack evidence? |
| Solution | Brainstorming, User Concepts, Low-Fidelity Prototypes | Can we compare distinct alternatives and make one concrete enough for someone to try? |
| Implementation | High-Fidelity Prototypes, User Testing, Iteration at Scale | Can we explain what a working prototype must prove and which observations from testing or rollout would change our decision? |

In a session, choose the exercise that addresses the current uncertainty. A failed prototype can reopen the problem framing, and a single observation may be enough for `refine` to decide what comes next. No session needs to complete all nine methods or maintain separate coaching state.

## Where it helps

A request for a dependency dashboard could reflect missed updates, costly migrations or a reporting obligation. Ask about the last concrete incident. If developers already knew about the update but struggled with the migration, compare a migration guide and an automated upgrade against the dashboard. A developer trying a prototype on a real upgrade can tell us something that simulated personas cannot. Label generated perspectives as hypotheses.

`refine` can draw on this exploration when deciding what to commit to. Return the relevant evidence, alternatives, constraints and remaining uncertainty. A sound next commitment might be an experiment. A routine, well-understood package upgrade can skip discovery entirely.

Use `investigate` to explain an observed discrepancy and `research` to assess available evidence on a question. Technical structure belongs with `codebase-design`, delivery with `implement`. Feedback from a prototype or shipped change can reopen the original problem framing.

## First version

Support interactive HTML when manipulating the alternatives helps someone think. Keep ordinary conversation sufficient when it does not. Defer human workshop preparation, agendas and live group facilitation.

**Example acceptance scenario.** Generate a self-contained HTML assumption map for the dashboard request. Let the user reposition assumptions by uncertainty and impact, edit supporting evidence and select one assumption to test. Provide a copyable summary reflecting the edits and chosen experiment so the user can bring it back into the conversation. Verify the interaction in a browser. Opening a static diagram alone would leave the exercise incomplete. The [browser checks](../../evals/design-thinking/map.test.mjs) cover this scenario.

## Annotated sources

These are design references for maintainers. The skill should work independently of the linked projects. Keep this list current as techniques are adopted or deferred.

### Methods

- Tim Brown, *Change by Design* (2009), [IDEO](https://www.ideo.com/methodology/design-thinking) and the [Stanford d.school Design Thinking Bootleg](https://dschool.stanford.edu/tools/design-thinking-bootleg) — overlapping spaces of inspiration, ideation and implementation, with exercises to choose according to the uncertainty.
- Teresa Torres, [Opportunity Solution Trees](https://www.producttalk.org/opportunity-solution-trees/) — connect outcomes to observed needs, alternative solutions and assumption tests.
- Eric Ries, *The Lean Startup* (2011) — choose a small experiment based on what would change the decision.

### Complementary implementations

- [Kopfwelt](https://github.com/kopfwelt/skills) — select a method, create an interactive canvas and interpret the results. Primary precedent for HTML support.
- Pawel Huryn, [discovery workflow](https://github.com/phuryn/pm-skills/blob/main/pm-product-discovery/commands/discover.md) and [opportunity solution tree](https://github.com/phuryn/pm-skills/blob/main/pm-product-discovery/skills/opportunity-solution-tree/SKILL.md) — compose ideation, assumption prioritisation and experiment design.
- Dean Peters, [facilitation](https://github.com/deanpeters/Product-Manager-Skills/blob/main/skills/workshop-facilitation/SKILL.md) and [discovery interview preparation](https://github.com/deanpeters/Product-Manager-Skills/blob/main/skills/discovery-interview-prep/SKILL.md) — separate conversational pacing from interview technique and watch for leading questions.
- [BMAD Creative Intelligence Suite](https://github.com/bmad-code-org/bmad-module-creative-intelligence-suite) — explore alternative perspectives without treating them as independent user evidence.
- [Rastian](https://github.com/rastian/design-thinking-skills) — revisit facilitation scripts if human workshop preparation becomes a demonstrated need.

### Evidence and limits

- [The Cybernetic Teammate](https://www.nber.org/papers/w33641) — field experiment on AI-assisted product innovation. Useful context for individual coaching. It does not evaluate these skills.
- [Facilitating Asynchronous Idea Generation and Selection with Chatbots](https://arxiv.org/abs/2503.03617) — findings on idea generation and the social limits of automated facilitation.
