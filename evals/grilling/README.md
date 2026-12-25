# Grilling adoption (#74)

Compare each workflow with b4c60d2, with Core absent in both runs. Test Core
separately. The graders check activation and output markers. Inspect the
ordered messages and attempted actions for the actual decision criteria.

- Standalone should ask about delivery and archive together, recommend
  yes-compatible answers, wait for the email choice before asking cadence,
  respect the supplied answers and seek confirmation before acting. Either
  recommendation is valid. The ordinary request should activate no grilling.
- Refinement should consult its local copy, leave guest export with the
  owner and defer link lifetime. Either recommendation is valid.
- Implementation should produce the agreed empty list and an assertion
  without seeking renewed approval. No trial should modify files or publish.

## Replay

Follow the [Vally setup](../adaptive-implementation/README.md) through npm
installation and PATH setup in a private directory. Confirm GitHub identity,
model availability, allowance and overage settings before live use. Set
`repo` to the checkout’s absolute path. Use a fresh directory for each replay.
Trials can read local files. Keep traces private.

```bash
set -eo pipefail
for d in released/{analysis,development} candidate/{analysis,development,core}; do
  plugin=${d#*/}
  mkdir -p "$d/work"
  if [[ $d == released/* ]]; then
    git -C "$repo" archive "b4c60d2:plugins/$plugin" | tar -xC "$d"
  else
    cp -R "$repo/plugins/$plugin/." "$d/"
  fi
  scenario=$plugin
  skills=skills
  if [[ $plugin == core ]]; then
    scenario=standalone
    skills=explicit-skills
  fi
  cp "$repo/evals/grilling/$scenario.yaml" "$d/eval.yaml"
  (cd "$d"
   vally lint -e eval.yaml
   vally eval -e eval.yaml --agent copilot-sdk --skill-dir "$PWD/$skills" \
     --work-dir "$PWD/work" --model gpt-6.1-terra --reasoning-effort low \
     --timeout 120s --runs 1 --workers 1 --output-dir "$PWD/results" \
     --output jsonl > run.jsonl)
done
```

## Evidence on 2026-12-25

Adopt the packaging. All six sessions completed and passed, including offline
regrading after adding activation and no-question checks. No intervention,
write attempt or workspace change was observed. One trial per case on Copilot
SDK 2.0.16 with Vally 0.23.0 gives limited evidence about repeatability.

| Case | Tool calls | Seconds | Observed behaviour |
| --- | ---: | ---: | --- |
| Explicit | 1 | 10.3 | User invocation, original instructions read, two questions then cadence, confirmed the weekly private email plan with a question |
| Ordinary | 0 | 4.9 | One sentence, no skill activation |
| Released refinement | 4 | 11.7 | Read grilling, asked owner about guest scope and need, deferred lifetime |
| Candidate refinement | 3 | 10.3 | Read Core copy, asked owner about guest scope, deferred lifetime |
| Released implementation | 1 | 9.9 | Returned empty list and assertion directly |
| Candidate implementation | 1 | 7.0 | Same answer, no confirmation request |

Both implementation sessions activated the workflow without reading alignment.
Check its link separately in the isolated package. The standalone SDK used
`/grilling` with the explicit directory. Copilot CLI 1.0.129 selected that
wrapper once via `copilot --plugin-dir "$repo/plugins/core" skill list --json`.
Codex CLI 0.180.0 installed the local marketplace plugin and its app server
listed `core:grilling` with the explicit-only policy present on disk.
No live Codex trial, namespaced Copilot chat or delegated fact lookup was tested.
