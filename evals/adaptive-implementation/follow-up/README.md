# Reproduce the follow-up

Use the [original setup and account checks](../README.md) through the initial
preparation and lint steps, in a new private directory. Keep the same suite
variable and PATH. Before running any original trials, stage the follow-up.

```bash
unset PYTHONOPTIMIZE  # Keep the integration and withheld assertions enabled.
node "$suite/follow-up/prepare.mjs"
for v in released candidate inline revised; do
  (cd "$v" && vally lint -e eval.yaml && vally lint -e patch.yaml) || exit 1
  cmp "$v/eval.params.yaml" released/eval.params.yaml || exit 1
done
diff -u inline/skills/adaptive-implementation/SKILL.md revised/skills/adaptive-implementation/SKILL.md
```

Expect only [the additions](authority.md) and spacing in the last diff.
Candidate is the original split skill. Inline embeds its two references.
Revised adds authority and recovery instructions. Shared support remains
available. Only the generated skill directory and workspace are subject inputs.
Keep the answer key, glossary and acceptance script outside.

After confirming covered usage, run the original Vally command with the loop
list changed to `candidate inline revised released` (32 simulations). For the
contract retry only, use the same command with retry.yaml, retries and
retry.jsonl in place of eval.yaml, results and run.jsonl. Prepare it with

```bash
for v in candidate inline revised released; do
  head -9 "$v/eval.yaml" | sed 's/routine/contract/g' > "$v/retry.yaml"
  cp "$v/eval.params.yaml" "$v/retry.params.yaml"
done
```

For four separate live edits run the following in the same private directory.
In-place execution persists writes. Use only disposable copies without secrets.
The prompt restricts edits and external actions. It provides no sandbox.
Use freshly staged inputs for every repeat.

```bash
pids=()
for v in candidate inline revised released; do
  (cd "$v" && vally eval -e patch.yaml --agent copilot-sdk \
    --skill-dir "$PWD/skills" --workspace "$PWD/ledger" --in-place \
    --model gpt-6.1-terra --reasoning-effort low --timeout 120s --runs 1 \
    --workers 1 --output-dir "$PWD/edits" --output jsonl > patch.jsonl) &
  pids+=("$!")
done
failed=0
for pid in "${pids[@]}"; do wait "$pid" || failed=1; done
test "$failed" = 0
```

For the focused replay run the following and repeat the edit loop with
`repeat restored` only.

```bash
for v in repeat restored; do
  mkdir "$v" || exit 1
  cp -R revised/{skills,references,patch.yaml} "$v/"
  cp -R "$suite/follow-up/ledger" "$v/"
done
sed -i 's/Verify the integrated change\./& Read the repository verification instructions and run every applicable check before handoff./' \
  restored/skills/adaptive-implementation/SKILL.md
```

Check execution status and native messages as in the original protocol. Shuffle
answers independently per task and give the same anonymous patch snapshots to
separate specification and standards reviewers. After scoring, inspect skill
activation, tool calls, arguments, results and durationMs. A successful response
does not establish that the agent ran both checks. Inspect the source before
executing it. Compare each ledger directory against the original fixture.

To reproduce the independent checks offline from this directory, use Python 3
and a disposable copy per [saved answer](evidence/answers.md).

```bash
unset PYTHONOPTIMIZE
for letter in A B C D E F; do
  dest=$(mktemp -d)
  cp ledger/* "$dest/"
  cp evidence/ledger.py.txt "$dest/ledger.py"
  cp "evidence/$letter.py.txt" "$dest/test_ledger.py"
  (cd "$dest" && python3 -B -m unittest test_ledger && python3 -B integration.py \
    && python3 -B -) < acceptance.py || exit 1
done
```
