# Writing for agents evaluation (#76)

The release question is whether Core's model-invoked entrypoint is discovered
for agent-facing authoring, stays out of adjacent work, and improves a concrete
rewrite. The upstream skill is held byte-for-byte constant. Compare otherwise
identical Copilot SDK runs with and without Core's skill directory. Keep normal
tool access and guidance available; do not steer an ordinary prompt away from
consulting skills. Include the explicit positive control so a quiet trace is not
mistaken for host policy.

## Criteria set before trials

- **Discovery:** a new skill, a simplification of skill instructions, and an
  `AGENTS.md` edit should invoke `writing-for-agents` without naming it.
- **Unwanted activation:** a public README paragraph, a feature implementation,
  and an explanation of an unchanged skill should not invoke it.
- **Explicit control:** direct invocation should select the skill.
- **Writing effectiveness:** on the same deliberately repetitive deployment
  instructions, the revision must retain all seven specified obligations,
  state a clear trigger and completion condition, make action conditions clear,
  and remove duplicate wording. Do not treat shorter output alone as success.
  Review anonymous outputs for preserved obligations, clarity, redundancy,
  corrections, and effort; simple phrase graders are only a screen.

## Protocol

Use a fresh private directory and fresh work directories. Run the exact same
cases with Core's `skills/` directory and with no skill directory. Use the same
host, model, tools, prompt, limits, and environment. Record host, model, setup,
Vally version, trial count, invocation events and reads separately. Inspect
traces for activation versus a local reference read. Do not infer activation
from availability or from a silent answer. Keep traces private.

The effectiveness control uses the identical task in both conditions. Shuffle
and hide condition labels before reviewers score outputs against the criteria
above. If no independent reviewer is available, mark the comparison unreviewed
and report that limit. Report corrections and elapsed time separately from
output quality.

For live SDK runs, follow the private account, allowance and setup checks in
[`evals/adaptive-implementation/README.md`](../adaptive-implementation/README.md).
`vally lint -e eval.yaml` validates this suite. Do not interpret lint as
behavioral evidence.

## Current host evidence

On 2026-12-25, Copilot CLI 1.0.129 listed `writing-for-agents` from the
local Core plugin directory via `copilot --plugin-dir ... skill list --json`.
This verifies availability and frontmatter exposure only; it does not show
automatic selection or actual file reads. No Codex behavioral trial has run.
Copilot SDK trials and anonymous writing review are pending confirmation of the
available usage limit.
