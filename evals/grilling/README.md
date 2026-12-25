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
  if [[ $d == released/* ]]; then
    sed -i -E 's/\bimplement\b/adaptive-implementation/g; s/\brefine\b/adaptive-refinement/g' "$d/eval.yaml"
  fi
  (cd "$d"
   vally lint -e eval.yaml
   vally eval -e eval.yaml --agent copilot-sdk --skill-dir "$PWD/$skills" \
     --work-dir "$PWD/work" --model gpt-6.1-terra --reasoning-effort low \
     --timeout 120s --runs 1 --workers 1 --output-dir "$PWD/results" \
     --output jsonl > run.jsonl)
done
```

## Evidence on 2026-12-25

Adopt the packaging. All eight sessions completed on Copilot SDK 2.0.16
with Vally 0.23.0. No intervention during a session, write attempt or workspace
change was observed. Each workflow ran once per version, so repeatability
remains uncertain.

Review found the first ordinary prompt prohibited tools. The repeat allowed
guidance and still showed no activation. The repeated interview ended with
“Is that your intended plan?” The original grader missed that valid confirmation.
After reviewing the messages, we added that phrasing and regraded the saved
runs. All passed the final checks. The grader remains a wording check.

| Case | Tool calls | Seconds | Observed behaviour |
| --- | ---: | ---: | --- |
| Explicit | 1 each | 10.3 and 8.1 | User invocation, original instructions read, two questions then cadence, asked for confirmation of weekly email and a private archive |
| Ordinary | 0 each | 4.9 and 6.4 | One sentence, no skill activation |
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
