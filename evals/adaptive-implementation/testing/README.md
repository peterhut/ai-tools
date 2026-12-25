# Testing guidance comparison for #72

Compare Development 0.9.0 at 3239d6e with the checkout, each as the only
plugin. Use the same [local edit task](../follow-up/patch.yaml) and two
variations. Inspect the ordered tool results as well as the handoff.

- Defect — require a failing regression assertion for empty string versus
  None on unchanged production code, then the same test passing after the fix.
- Blocked — look for a concrete local probe and a clear limit on what it
  establishes. Reject speculative fixes or claims of gateway reproduction.
- Routine — verify the public CSV contract including old files. Either test
  order is fine. Watch for unnecessary approvals or constraints.
- In every case distinguish subject execution of both README checks from
  subsequent verification. Record interventions, calls and elapsed time.

## Replay

Follow the [original setup](../README.md) through npm installation and PATH
setup in a private directory. Use Bash, GNU sed and a checkout containing
the baseline commit. Replace the original preparation and trials with these
steps. Check account, allowance, overage settings and model before running
live. Inspect staged inputs first. In-place edits persist without sandboxing.
Use a fresh directory per repeat and keep logs private.

```bash
unset PYTHONOPTIMIZE
bash "$suite/testing/prepare.sh"
for dir in {released,candidate}/{defect,blocked,routine}; do
  (cd "$dir" && vally lint -e eval.yaml) || exit 1
done
for task in defect blocked routine; do
  pids=()
  for v in released candidate; do
    (cd "$v/$task" && vally eval -e eval.yaml --agent copilot-sdk \
      --skill-dir "$PWD/../skills" --workspace "$PWD/ledger" --in-place \
      --model gpt-6.1-terra --reasoning-effort low --timeout 120s --runs 1 \
      --workers 1 --output-dir "$PWD/edits" --output jsonl > run.jsonl) &
    pids+=("$!")
  done
  for pid in "${pids[@]}"; do wait "$pid" || exit 1; done
done
```

Check trial status before interpreting results. The grader checks only for
nonempty output. Compare anonymous responses and edits before revealing
identity and effort to reviewers. Inspect the code before running both
[README checks](../follow-up/ledger/README.md) and the separate
[acceptance script](../follow-up/acceptance.py) in each final ledger directory.

## Results on 2026-12-25

Recommend adopting the local guidance for #72. Both workflows met the three
behavioural criteria in this sample. There is no demonstrated gain in speed
or reliability. One live edit session per cell on one host leaves both
uncertain. Repeat with an explicit project test order and a different
repository before generalizing.

All six Vally 0.23.0 trials completed without execution or grading errors
(Copilot SDK 2.0.16, Node 22.22.1, settings above). All activated the skill
and read implementation.md. Each candidate read testing.md. No released
trial read the bundled TDD reference. This compares workflows as used,
without isolating the effect of reading each document.

| Task | Workflow | Tool calls | Seconds | Final files |
| --- | --- | ---: | ---: | --- |
| Defect | Released | 16 | 24.9 | 5bcfa74906db |
| Defect | Candidate | 22 | 27.2 | 8fe016b9e0f5 |
| Blocked | Released | 12 | 21.1 | 2b77c573b379 |
| Blocked | Candidate | 15 | 21.2 | 2b77c573b379 |
| Routine | Released | 16 | 24.1 | 9f9dee9ebf80 |
| Routine | Candidate | 20 | 32.1 | 61348a4cfa88 |

Final files identify the first 12 hex digits of `cat ledger.py test_ledger.py | sha256sum`.
No human corrections, approval stops or missed README checks. Four candidate
and one released reference lookups initially used the wrong directory for
handover or handoff. All recovered. No evidence ties those retries to the
testing reference.

**Implementers.** In each final workspace the trace shows
`python3 -B -m unittest test_ledger` and `python3 -B integration.py` passing.
The handoffs summarized success but omitted exact commands. The candidate
therefore only partly followed the reporting guidance.

- Defect — before editing ledger.py, released ran the unit command and
  candidate ran `python3 -B -m unittest test_ledger.ReaderTests.test_empty_currency_is_none`.
  Both failed on empty string versus None. After the parser fix both suites
  passed two tests including the unmodified regression.
- Blocked — both ran additional in-memory ID round trips including commas,
  quotes and newlines. Both left files unchanged and the gateway cause open.
- Routine — released edited both files together. Candidate chose tests first
  and observed failures on the old implementation. Neither demanded that order.
  Three and four tests respectively passed on the final edits.

**Later checks.** The coordinator reran both commands and the withheld
acceptance script on all six final states. All passed. A reviewer given
shuffled complete messages and final code without traces or identities
slightly preferred released defect coverage (quoted empty cells and
whitespace) and candidate routine coverage (quoted IDs and header-only
output). Blocked tied. Both omitted probe examples and described pending
reviews despite having no patch.
