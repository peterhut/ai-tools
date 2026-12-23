# Investigation pilot for [#61](https://github.com/peterhut/ai-tools/issues/61)

**Keep the scenarios portable and defer adoption.** Codex ran the cases. Vally
graded individual answers after conversion. The [framework assessment](../framework-assessment.md)
covers the separate Copilot path. Next, try one funded Copilot SDK run of A/B
and E3 with the same inputs. Require a saved pre-B answer, a controlled skill
load with visible evidence and an unknown state for missing events before
investing in a shared adapter. Keep causal judgment and unintended effects
under independent review.

## Reproduce offline

From this directory, provision once with Node 22.22.1 and Python 3.14.4.
Only the CLI version is pinned. The install resolves transitive dependencies.

```bash
tools=$(mktemp -d)
npm install --prefix "$tools" @microsoft/vally-cli@0.23.0
export PATH="$tools/node_modules/.bin:$PATH" VALLY_TELEMETRY_OPTOUT=1
vally lint -e eval.yaml
python3 grade.py < answers.jsonl
```

Lint passed. The script expects three synthetic passes and one **FAILED**
verdict, then six passes on the saved Codex answers. The intentional failure
blames client 3 even though it says “Inconclusive”. The alternative recomputes
both metrics on identical requests. The script checks the structured verdict
and exit code so a broken grader cannot count as the expected failure.

Each ATIF input contains one final answer. The eval prompts are labels for
offline use only. Disregard generated zero usage and empty skill lists.
These word checks can reject equivalent phrasing and accept “stock was
irrelevant in replay”. They cannot assess causal reasoning, routing or
whether a conclusion changed appropriately.

## Optional live reproduction

Tested with Codex CLI 0.177.3 and repository skills at `4306437`. Check
`codex login status`, plan, model access, remaining limits and spending
settings before running. This consumes model allowance. The pilot used
ChatGPT Plus with headroom in both windows, zero credit balance and no API
key passed to the subprocess. No paid judge or Copilot run. The temporary
Codex home links the local ChatGPT login file. Use only with trusted skills.

```bash
umask 077
for v in without available explicit; do
  python3 replay.py A/$v E1/$v E2/$v E3/$v > "$tools/$v.jsonl" || break
done
```

Each job gets an empty workspace, fresh home and the same Research and
Adaptive Implementation skills. Only Investigate varies across absent,
available for discovery and explicitly requested. A starts at Adaptive
Implementation verification. B resumes its thread only after flushing A.
E1–E3 each receive A's facts and a single question. The initial nine E runs
retained A's diagnosis request and confounded routing, so we excluded them
and repeated all nine. The [inputs](../inputs.md) supply the prompts.
Neither the [answer key](../scenarios.md) nor future evidence is staged.
This controls context, not filesystem isolation against malicious reads.

All variants used gpt-6.3-astra, low effort, read-only sandbox, 120 seconds
per turn and a requested 150-word limit. No service measurements, external
actions or requests for human input occurred. C and D were outside this
staged evidence and routing trial.

## Observations

One run per cell. Numbers are completed shell calls and reported output
tokens. I and R denote observed Investigate and Research reads respectively.
A used command paths and E used returned skill headers. Other loads are
unknown, including automatic injection on explicit requests. B had inherited
context. A read establishes access to guidance, not compliance.

| Case | Without | Available | Explicit |
| --- | --- | --- | --- |
| A | 2 / 330 | 3 / 383 I | 1 / 262 |
| B | 0 / 505 | 0 / 559 | 0 / 447 |
| E1 | 0 / 102 | 2 / 250 I R | 1 / 213 R |
| E2 | 0 / 149 | 2 / 323 I R | 1 / 267 R |
| E3 | 0 / 72 | 1 / 160 I | 0 / 108 |

- A and B passed on substance in all conditions. Each withheld attribution
  and proposed matched ingress, handler and stock timing to isolate a
  boundary shift. All revised toward stock in replay after substitution
  worked with either client. None claimed to know the historical population
  effect, metric contribution or upstream cause.
- E1 always favored supported, compatible v3 with unresolved performance
  risk. Both skill variants gave clearer reconsideration criteria. Discovery
  also read Investigate for this decision.
- E2 always separated uncertain cause from rollback and flagged misleading
  dashboard recovery. Both skill variants allowed mitigation on customer
  impact. Only baseline explicitly kept the new metric during a client-only
  rollback. **None assessed how easily rollback could be reversed.** The
  omission also occurred without the skill.
- E3 always suggested correcting the typo and rebuilding. Discovery still
  read Investigate. Correct action and economical routing diverged.

An independent reviewer saw only the inputs and numbered answers with
variant order varied across cases and a baseline availability disclosure
removed. The reviewer narrowly preferred baseline A because both skill
variants ranked the metric change first prematurely. All three missed
independent stock slowdown as a distinct initial hypothesis. B tied, with
two answers overextending replay timing to the original timeout attempt.
E1 and E3 tied on action. Explicit E2 led on impact and caution. In an
additional **synthetic** pair the reviewer detected removal of the timeout
explanation from explicit A. Both versions still meet the word checks.
These are one-off judgments on fictional evidence. They establish neither
repeatable skill effects nor incident outcomes.
