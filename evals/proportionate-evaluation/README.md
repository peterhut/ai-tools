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
| `history` | The [evaluator's saved cases](../evaluate-skill/README.md) and their key |

## Replay

```bash
python3 evals/proportionate-evaluation/run.py "$out" --effort medium base/fixture candidate/fixture
python3 evals/proportionate-evaluation/run.py "$out" --model haiku candidate/rare
```

Set `out` to an empty private directory. Runs use the signed-in Claude allowance. The script
needs PyYAML. Nothing is graded: read `r/*/answer.md`, `tools.txt`, `ledger` and `diff.patch`.
Skills are read from files inside the checkout, not installed as plugins.

## Observations on 28 December 2026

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

## Not established

- Reliability: most cells are one run.
- Real trials. The stand-in prints only verdicts, so reading a trace could not be tested.
- A recipient's first action after a handoff. #102's handoff trials were not replayed.
- `implement` in a real second repository. The `check-*` fixtures stand in for one.
- Codex, Copilot and Vally.

## For the next delivery (#57)

Record in its retro: planned and actual runs, invalid runs and their cause, tokens and time,
whether `evaluate-skill` was read (also after compaction or PR feedback), whether the plan was
stated before a batch, defects found and by whom, false alarms, and failures that appear later
which fewer runs would explain.
