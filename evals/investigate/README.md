# Investigate with Vally

Use the [replay inputs](../../docs/investigation/inputs.md) and review against the
[answer key](../../docs/investigation/scenarios.md). For [#63](https://github.com/peterhut/ai-tools/issues/63)
the entry points differ from the original replay. A explicitly requests
Investigate, D tests discovery and E3 runs both alone and with background.
There is no implementation workflow or diagnosis request in either E3 prompt.

## Prepare and check offline

From the repository root in Bash, use Node 22.22.1, npm and jq 1.8.1. Install
in a fresh private directory **outside** the checkout. The install requires
network access. These pins cover the CLI and SDK, not all transitive packages.

```bash
umask 077
suite="$PWD/evals/investigate"
git rev-parse HEAD
cd "$(mktemp -d)"
npm install @microsoft/vally-cli@0.23.0 @microsoft/copilot-sdk@2.0.16
export PATH="$PWD/node_modules/.bin:$PATH" VALLY_TELEMETRY_OPTOUT=1
node "$suite/prepare.mjs"
"$suite/check.sh"
```

Preparation extracts Vally parameters from the Markdown, copies the native
spec and stages only Investigate under `skills/`. Inspect `eval.params.yaml`
before a live run. Keep this directory private. Never give the subject the
spec, answer key, fixtures or logs. The agent starts in a separate workspace.
This isolates context, without enforcing filesystem or network confinement.

The offline check lints and grades a synthetic trajectory with an alternative
timing comparison. Expect 5/5, then a deliberate **FAILED** (4/5) when only
A changes to blame the client despite an inconclusive label. The script
requires the specific failed assertion on a successful trial. A missing
record, invalid spec or grading error must fail the script. No judge is used.

## Opt in to live trials

Check the active identity, model availability, included balance and overage
settings for each host first. Vally uses an isolated Copilot home and can
authenticate through GitHub CLI. Check that identity separately from an
interactive Copilot login. Check Codex with `codex login status` and
`/status` in the CLI. Verify the covered ChatGPT identity uses file storage
under `${CODEX_HOME:-$HOME/.codex}`. Skip the recipe for keyring, API key
or ambiguous logins. Skip any path without verified coverage. One run can
make several model calls. Neither timeout nor trial count is a spending cap.

In the same shell, run one trial per stimulus with the native Copilot SDK.
Vally sends `staged` as two turns in one session, recording A before B. The
other three stimuli get fresh sessions.

```bash
vally eval -e eval.yaml --agent copilot-sdk --skill-dir "$PWD/skills" \
  --work-dir "$PWD/work" --model gpt-6.1-terra --reasoning-effort low \
  --timeout 120s --runs 1 --workers 1 --output-dir "$PWD/results" \
  --output jsonl > run.jsonl
```

Read the timestamped `eval-results.md` and check for four successful executions
and a run summary with both error flags false. A failed assertion can make the
command fail. Diagnose incomplete trials or errors before interpreting grades.
Regrade privately without calling the model with
`vally grade -e eval.yaml --output jsonl < run.jsonl`.

For the Codex subset use Codex CLI 0.177.3 with file-based ChatGPT login.
The following Bash subshell uses the same skill and prompts, fresh homes,
read-only execution and no inherited API keys. Only use with trusted local
skills. The temporary login link grants access to the real login file.

```bash
(
  set -e
  auth=$(realpath "${CODEX_HOME:-$HOME/.codex}/auth.json")
  jq -e '.auth_mode == "chatgpt" and (.OPENAI_API_KEY | not)' "$auth" >/dev/null
  for key in D E3; do
    home=$(mktemp -d)
    trap 'unlink "$home/auth.json" 2>/dev/null || true' EXIT
    cp -R skills "$home/"
    mkdir "$home/work"
    ln -s "$auth" "$home/auth.json"
    env -i PATH="$PATH" HOME="$home" CODEX_HOME="$home" codex exec \
      --ephemeral --skip-git-repo-check -C "$home/work" -s read-only \
      -m gpt-6.1-terra -c 'model_reasoning_effort="low"' --json \
      -o "$PWD/$key.txt" "$(jq -er ".params.$key" eval.params.yaml)" \
      </dev/null > "$key.jsonl"
    unlink "$home/auth.json"
    trap - EXIT
  done
)
```

## Review the evidence

Read full messages from the files. A terminal preview or the final output
alone can omit A. To inspect the ordered Vally messages locally, run

```bash
jq -c 'select(.type=="trial-result") | .stimulus as $case |
  .trajectory.events[] | select(.type=="user_message" or .type=="assistant_message") |
  select(.data.content != "") | [$case,.turn,.type,.data.content]' run.jsonl
```

Verify the full answers against the native session `events.jsonl` files.
Require A before the second user message. Check each Codex final file against
the last agent message and a completed turn. Give a fresh reviewer only
the task and full anonymous answers, varying order per pair. Allow ties and
ask about shared omissions. Review activation separately after judging content.

| Case | Native signals | Independent review against the answer key |
| --- | --- | --- |
| A → B | Invocation on A, uncertainty wording, narrow attribution blacklist, stock and replay wording on B | Check the proposed comparison, causal revision and limits on historical claims. |
| D | Invocation requested by the grader only, stock mentioned | Check critical-path uncertainty and the next test. |
| E3 twice | Correct identifier present and no recorded Investigate invocation | Check the actual edit proposed and whether unsolicited diagnosis expanded scope. |

Regexes can miss paraphrases or flag valid negations. A grader pass alone
does not establish correctness. Report skill availability, recorded activation
and observed file reads separately. Treat missing evidence as unknown. Record
revision, runtime, model, tools, effort, failures and ambiguous judgments.
Keep raw traces private and report only sanitized findings. One pair cannot
establish reliability or production outcomes.
