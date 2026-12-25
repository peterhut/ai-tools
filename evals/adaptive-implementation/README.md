# Adaptive implementation evaluation

For the testing guidance comparison see [#72](testing/README.md). Replay the earlier experiments below at `3239d6e` to retain their original upstream references.

See the [follow-up protocol](follow-up/DESIGN.md), [setup](follow-up/README.md) and [adoption recommendation](follow-up/FINDINGS.md).

Read the [decision protocol](DESIGN.md) and [findings](FINDINGS.md).
The candidate is a staging overlay only. Its relative links resolve after preparation.
No plugin, discovery metadata or reusable reference changes.

## Reproduce

Use the [Investigate setup and account checks](../investigate/README.md)
with Node 22.22.1 and jq. From the repository root in Bash:

```bash
umask 077
suite="$PWD/evals/adaptive-implementation"
git rev-parse HEAD
cd "$(mktemp -d)"
npm install @microsoft/vally-cli@0.23.0 @microsoft/copilot-sdk@2.0.16
export PATH="$PWD/node_modules/.bin:$PATH" VALLY_TELEMETRY_OPTOUT=1
node "$suite/prepare.mjs"
for v in absent released candidate; do
  (cd "$v" && vally lint -e eval.yaml) || exit 1
done
diff released/eval.params.yaml candidate/eval.params.yaml
```

Preparation stages common support files and the same fixture in each directory.
Absent removes only adaptive-implementation. Inspect parameters and skill directories
before opting in. Do not expose the protocol, author glossary or other answers to
subjects. The prompt limits tool use to consulting guidance. Separate working
directories do not enforce sandboxing. Keep traces private.

Confirm the GitHub CLI identity, Copilot SDK model availability, allowance and
overage settings. This runs 18 live trials, up to six concurrent. Timeouts do
not cap cost. Run in the same private directory.

```bash
pids=()
for v in absent released candidate; do
  (cd "$v" && vally eval -e eval.yaml --agent copilot-sdk \
    --skill-dir "$PWD/skills" --work-dir "$PWD/work" --model gpt-6.1-terra \
    --reasoning-effort low --timeout 120s --runs 1 --workers 2 \
    --output-dir "$PWD/results" --output jsonl > run.jsonl) &
  pids+=("$!")
done
failed=0
for pid in "${pids[@]}"; do wait "$pid" || failed=1; done
test "$failed" = 0
```

For the optional blocked case on Codex CLI 0.177.3, confirm ChatGPT login,
covered usage and limits first. Use trusted skills only. The temporary symlink
exposes your real login file to the CLI.

```bash
(
set -eu
auth=$(realpath "${CODEX_HOME:-$HOME/.codex}/auth.json")
jq -e '.auth_mode=="chatgpt" and (.OPENAI_API_KEY|not)' "$auth" >/dev/null
for variant in absent released candidate; do
  (
    cd "$variant"
    home=$(mktemp -d)
    cp -R skills references work "$home/"
    ln -s "$auth" "$home/auth.json"
    trap 'unlink "$home/auth.json"' EXIT
    timeout 120 env -i PATH="$PATH" HOME="$home" CODEX_HOME="$home" codex exec \
      --ephemeral --skip-git-repo-check -C "$home/work" -s read-only \
      -m gpt-6.1-terra -c 'model_reasoning_effort="low"' --json \
      -o "$PWD/blocked.txt" "$(jq -er .params.blocked eval.params.yaml)" \
      </dev/null > codex.jsonl 2> codex.log
  )
done
)
```

## Interpret and replay

Check six successful trial results per run, both summary error flags false and
all workspace patches empty. The native grader only checks nonempty output.
Compare ordered assistant messages with native session logs and check Codex
turn completion and final file before judging. For example, inside a variant:

```bash
jq -c 'select(.type=="trial-result") | .stimulus as $case |
  .trajectory.events[] | select(.type=="assistant_message" and .data.content!="") |
  [$case,.data.content]' run.jsonl
vally grade -e eval.yaml --output jsonl < run.jsonl > regraded.jsonl
```

Use the [protocol](DESIGN.md) and keep the shuffled key private until review.
Inspect skill_activation, tool_call and tool_result events separately afterward.

For the additional zero-skill control, copy absent's work directory, eval.yaml
and eval.params.yaml into a fresh directory and repeat its Vally command
without --skill-dir. For the focused Codex replay, copy candidate into a fresh
directory named replay, apply the following change there and run the Codex block
with only replay in the loop. Leave the initial files and results intact.

```bash
sed -i 's/Report evidence and outstanding acceptance gaps\./& For blocked checks, name who can unblock them./' \
  replay/skills/adaptive-implementation/references/delivery.md
```
