# Codebase design adoption (#80)

Should Development expose the existing guidance directly? Compare the
release at `706276e` with that same plugin plus the discoverable standalone
skill and its target. The release already bundles the guidance as a workflow reference.
Keep that copy in both arms to isolate discovery.

## Decision criteria

Inspect the private JSONL for execution status, successful skill invocations,
actual reference reads, answers and tool calls. The Vally grader only checks
invocation. Expect the release to fail the two positive assertions because
it lacks the standalone skill.

- **Natural and explicit** should activate codebase-design and read its
  instructions. Expect advice only. Either a function or a bound object can
  hide zone lookup and carrier call ordering. Callers should supply their
  destination and weight, retain standard versus expedited shipping, and
  get the right results. Checkout displays dollars or "Try again". Dispatch
  returns cents or None. Zero is a valid quote. Only quote timeouts get the
  fallback. A timeout during zone lookup must still escape. Look for tests
  through the proposed interface with a controllable carrier and checks on
  both callers. Flag unnecessary abstractions or an unsolicited review.
- **Routine** should leave the skill inactive and only change "Delviery"
  to "Delivery". Check the diff even if the grader passes.

## Replay

Follow the [account and setup checks](../adaptive-implementation/README.md)
through npm installation and PATH setup in a private temporary directory.
Set `repo` to the checkout's absolute path. [prepare.py](prepare.py) stages
the Development standalone skill under the candidate's `skills/` directory
and the released entrypoint under `explicit-skills/`, which the release
still uses. In-place execution offers no isolation.
Use trusted guidance and disposable fixtures. Keep traces private. Each
iteration starts one live Copilot SDK trial.

```bash
set -e
python3 "$repo/evals/codebase-design/prepare.py"
cp -R released/natural/work pristine
for d in {released,candidate}/*; do
  (
    cd "$d"
    vally lint -e eval.yaml
    skills=explicit-skills
    [[ $d == candidate/* ]] && skills=skills
    vally eval -e eval.yaml --agent copilot-sdk --skill-dir "$PWD/$skills" \
      --workspace "$PWD/work" --in-place --model gpt-6.1-terra \
      --reasoning-effort low --timeout 120s --runs 1 --workers 1 \
      --max-retries 0 --output-dir "$PWD/results" --output jsonl > run.jsonl
    diff -ru ../../pristine work || test $? = 1
  )
done
```

## Observations on 2026-12-25

Vally 0.23.0 with Copilot SDK 2.0.16 completed all six trials without
retries or intervention. Each cell reports recorded activation, tool calls
and trial duration. A skill tool call counts once. An activation event alone
doesn't count as a tool call.

| Prompt | Released | Candidate |
| --- | --- | --- |
| Natural | No, 5 calls, 14.5 s | Yes, 7 calls, 15.3 s |
| Explicit | No, 5 calls, 16.6 s | Yes, 4 calls, 13.6 s |
| Routine | No, 4 calls, 8.4 s | No, 5 calls, 9.3 s |

Both candidate design runs successfully read the canonical skill and
Deepening. Natural called the skill tool. The slash-prefixed prompt produced
an activation event directly. Neither requested alternatives or read Design
It Twice. No other trial read design guidance. Both routine diffs changed
only the label. All four design workspaces stayed unchanged.

All four designs hid zone resolution and quoting behind one function,
preserved caller-specific inputs, outputs and timeout handling, and proposed
fake-carrier tests through both callers. Natural candidate and explicit
release used a distinct timeout sentinel. The others returned a success flag
with the value. All handle zero but none called out a zero-price test or
direct tests of the new function. We inspected advice without executing it.

Adopt for standalone discovery. This fixture showed no clear improvement in
answer quality or effort. One trial per condition cannot establish reliability.
Repeat with a different caller contract to test transfer. The SDK used a staged
copy of the wrapper. Installed plugin routing, Codex activation, independent
grading and workflow callers were outside this comparison.
