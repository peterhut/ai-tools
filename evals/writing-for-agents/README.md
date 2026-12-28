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
- **Writing effectiveness:** compare two deliberately repetitive instruction
  sets with different decisive requirements. In the deployment case, the
  revision must retain all seven obligations, state a clear trigger and
  completion condition, make action conditions clear, and remove duplicate
  wording. In the migration-validator case, it must preserve the narrow trigger,
  supplied-example checks, request for a missing example, distinct outcomes, and
  no-edit boundary. Do not treat shorter output alone as success. Review
  anonymous outputs for preserved obligations, clarity, redundancy, corrections,
  and effort; simple phrase graders are only a screen. The second case varies
  the evidence to expose rote application of the first rewrite.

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

## Evidence on 2026-12-25

The pinned files matched the raw upstream tree at `adadb05629fd2a12717e1db6b4aa698116b6c3c9` byte for byte. Copilot CLI 1.0.129 listed `writing-for-agents` from the local Core plugin directory via `copilot --plugin-dir ... skill list --json`; this verified availability and frontmatter exposure, not activation.

Vally 0.23.0 with Copilot SDK 2.0.16 ran one trial for each of the nine cases in each condition using `gpt-6.1-terra`, low reasoning, two workers, a 120-second per-trial timeout, and no retries. The candidate condition exposed Core's skill directory. The control had no skill directory and staged the exact upstream tree under its work directory as a local reference. An initial control run without that tree was excluded and repeated. No Codex conversation trial was run. Development's bundled lifecycle-retro fallback was checked for byte equality and link consistency, but did not receive a separate runtime trial.

The candidate activated `writing-for-agents` on all three unnamed authoring requests and the explicit positive. It did not activate on the README, feature implementation, or unchanged-skill explanation. Candidate traces show reads of `SKILL.md` and `SKILL-MECHANICS.md` on authoring cases. The control did not activate the skill or read its available local reference. These traces distinguish selection from availability.

Separate one-run fallback checks ran with Core absent. The Analysis-only case activated `adaptive-refinement`, read its `skill-improvement.md` reference, then read the Writing for Agents guide from the Analysis fallback path without activating `writing-for-agents`. It made one incorrect first path attempt before reading the correct local path. The Improvement-only case activated `lifecycle-retro`, read the bundled upstream retro instructions, and then read the Improvement fallback guide without activating `writing-for-agents`. This checks the upstream retro caller and distinguishes local-reference reads from skill activation.

The Analysis check took 18.2 seconds and 5 tool calls; the Improvement check took 14.8 seconds and 4 calls. All deterministic output screens passed for both writing cases in both conditions; their phrase checks did not assess clarity.

A blind reviewer assessed the four complete, shuffled writing answers. For deployment instructions, neither condition produced fully specific readiness and rollback criteria or an unambiguous completion rule after failure. For migration-validator instructions, both conditions met the requested behavior; the candidate's wording was clearer about order, without a material difference in completeness. There was no clear writing-quality gain in these two single trials.

Candidate runs averaged 7.6 seconds with 21 tool calls total; controls averaged 5.9 seconds with 9 tool calls. The fallback check took 18.2 seconds and made 5 tool calls. No human correction or workspace edit was observed.

Results show successful discovery and no unwanted activation in this small Copilot SDK sample, but repeatability and broader writing benefit remain untested. Keep the packaging; do not claim a general improvement in writing effectiveness from this evidence. Reassess on later varied writing tasks.
