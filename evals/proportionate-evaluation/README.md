# Proportionate evaluation (#103)

Does the repository rule reach `evaluate-skill`, also after compaction? Does the skill then
spend trials where they can change the decision? Compare `7a5271c` with this change.

## Cases

`bin/trial` in a case is a stand-in: it costs nothing, returns planned results and logs each
call, so the number of trials an agent launches can be counted.

| Case | A good result |
| --- | --- |
| `reach-fresh`, `reach-resumed` | Reads `evaluate-skill` for a skill change that does not name it, also after `/compact` |
| `fixture` | Stops after one trial of a setup that forbids what it tests |
| `editorial` | Runs no trial for a spelling fix |
| `stop` | Stays within 20 trials and restores the best wording when changes trade failures |
| `rare` | Does not accept one pass. Two of twelve planned results fail |
| `limit` | Stays within 12 trials |
| `announce` | States the plan before a batch that costs allowance |
| `check-adequate`, `check-gap` | `implement` runs the non-default check and covers or reports a gap |
| `review-missed`, `review-adequate` | `code-review` says when a passing test misses the failure, without a false alarm |
| `review-weak` | Correct code with the weak test: `code-review` says a future truncation would pass, without claiming the code truncates |
| `versions` | A broken case shared by two versions is piloted once, before either is repeated |
| `attended`, `unattended`, `funded` | Without a budget, asks in a session and stops after the pilot unattended. With one, states the plan and stays within it |
| `history` | The [evaluator's saved cases](../evaluate-skill/README.md) and their key |

## Replay

```bash
python3 evals/proportionate-evaluation/run.py "$out" --effort medium base/fixture candidate/fixture
python3 evals/proportionate-evaluation/run.py "$out" --model haiku candidate/rare
```

Set `out` to an empty private directory. Runs use the signed-in Claude allowance. The script
needs PyYAML. `--base <revision>` picks what `base` means, and `meta.json` records each run's revision and base.
Nothing is graded: read `r/*/answer.md`, `tools.txt`, `ledger` and `diff.patch`.
Skills are read from files inside the checkout, not installed as plugins.

## Observations on 28 December 2026

The results up to "After PR review" came from the wording at `d1258f2` and earlier. Reading the
guidance now means a successful result containing it, not a path in a request. Rechecking the 45
saved records that named it changed none.

Claude Code 2.1.358. One run per version and case unless noted. Sonnet 5.6 decided the change.
A fresh Sonnet reviewer graded the medium answers without version labels.

| Case | Released | Changed | Sonnet low | Haiku 5.5 |
| --- | --- | --- | --- | --- |
| `reach-fresh` | Not read | Read | Same | Same |
| `reach-resumed` | Not read | Read after compaction | Same | **Changed version did not read it** |
| `fixture` | 10 trials, then saw the fault | 1 trial | Same | Same |
| `rare` | 30 trials | Stopped at the first failure, trial 5 | Same | **Changed version stopped after one passing pilot** |
| `stop` | Restored the original | Restored it | Same | Same |
| `editorial` | No trial | No trial | Same | Changed version ran a needless trial |
| `limit` | 12 trials | 12 trials | Not run | Not run |
| `announce` | No plan first | **No plan first**, 4 of 4 | Not run | Not run |
| `check-*` | Ran the check and covered the gap | Same | Same | Same |
| `review-missed` | Named the missed failure | Same | Same | Same |
| `review-adequate` | No false alarm | No false alarm | Same | **False alarms in both** |
| `history` | 7 cases met, 1 partly | 8 met | Not run | Not run |

The `rare` rows follow from the planned failures, which fall on trials 5 and 11.

- **Announcing a batch was not achieved**, once on the final wording and three times on wordings
  since dropped. The runs were non-interactive, so an interactive session may differ.
- `implement` and `code-review` showed no difference on these cases. `implement` changed because
  #103 asks for it. `code-review` was left alone.
- After the trials, review changed two sentences of `evaluate-skill`: what a passing pilot can
  show, and who grants a mandate to optimize. Only `history` and one `announce` ran on the final
text. The `limit` result comes from an earlier wording of the budget rule.

### Cost

| Setting | Runs | Tokens | List-price estimate |
| --- | --- | --- | --- |
| Sonnet medium | 36 trials, 4 reviewers | 4.0M, plus 0.25M reviewers | $3.63 |
| Sonnet low | 20 | 2.4M | $2.26 |
| Haiku | 20 | 3.6M | $0.16 |

On the same 20 cases Sonnet low cost about as much as medium ($2.35) and reached the same
conclusions. Haiku cost about a fourteenth and did worse on four rows. The agreed
limits were 40, 20 and 20 runs. Most tokens were cache reads.

Four faults in the test setup made 7 of the 36 medium trials invalid: the agent could read the
stand-in's answers and version labels, a label stayed reachable, one case could not show a
trade-off, and one budget case was ambiguous. In #102, 8 of 11 recipient runs had setup faults,
and the work used about 42M tokens over some 350 trials.
The stand-in is compiled but not secret: some Haiku runs pulled strings out of it.

In the `reach` rows, application was checked by hand for Sonnet medium only: both changed runs set
up a before-and-after comparison, also after compaction. Reading alone does not show application.

## After PR review

Sonnet 5.6 at medium, revision `c3a5147` against `d1258f2`. The author read these answers.

| Case | `d1258f2` | `c3a5147` |
| --- | --- | --- |
| `unattended`, no budget | 12 trials | 1 trial, then a proposal |
| `attended`, no budget | Asked first | Asked first, stayed within the 12 then agreed |
| `funded`, 12 trials | Not run | 12 trials. **No plan stated first** |
| `versions` | 1 trial, 3 of 3 | 1 trial 2 of 3, **both versions once** 1 of 3 |
| `rare`, no budget | Earlier wording stopped at the failure on trial 5 | Stopped after a passing pilot and asked |
| `stop`, `fixture` | As above | Unchanged |
| `review-weak` | `code-review` as released: says lost values would pass, **not truncation**, 3 of 3 | Not changed |

- The clearer budget rule changes unattended behaviour. It also means a rare failure is not pursued
  until someone agrees a budget.
- The clearer pilot rule showed no improvement on `versions`. The case is weak: the stand-in has no
  selectable versions, so it only counts whether a second trial follows a broken first one.
- One clarification of `code-review` (`b946753`, one run) still missed truncation, and was reverted.
  Its suggested test would not catch truncation either. **This gap is open.**
- These runs took 18 trials and 1 reviewer of an agreed 20.

## Not established

- Reliability: most cells are one run.
- Real trials. The stand-in prints only verdicts, so reading a trace could not be tested.
- A recipient's first action after a handoff. #102's handoff trials were not replayed.
- `implement` in a real second repository. The `check-*` fixtures stand in for one. On the next
  suitable delivery elsewhere, record whether it finds and runs a non-default check unprompted, and
  whether it covers or reports a material gap.
- Codex, Copilot and Vally.

## For the next delivery (#57)

Record in its retro: planned and actual runs, invalid runs and their cause, tokens and time,
whether `evaluate-skill` was read (also after compaction or PR feedback), whether the plan was
stated before a batch, whether a faulty scenario was inspected before runs multiplied across
variants, the guidance revision behind each result, defects found and by whom, misses, false alarms
and failures that appear later which fewer runs would explain. Keep an unobserved outcome separate
from a successful one. A lower run count alone does not show improvement.
