#!/bin/bash
# Run one staged trial through Codex with a fresh profile: run.sh released/rename-open-0
# Uses the ChatGPT login in ~/.codex and counts against its allowance.
set -eu
trial=$(realpath "$1") home=$(mktemp -d)
trap 'unlink "$home/auth.json"; rm -rf "$home"' EXIT
cp -R "$trial/skills" "$trial/references" "$home/"
ln -s "$(realpath "${CODEX_HOME:-$HOME/.codex}/auth.json")" "$home/auth.json"
codex() {
  env -i PATH="$PATH" HOME="$home" CODEX_HOME="$home" PYTHONDONTWRITEBYTECODE=1 timeout 900 codex exec "$@" \
    --skip-git-repo-check -m "${MODEL:-gpt-6.1-terra}" -c 'model_reasoning_effort="low"' \
    -c 'sandbox_mode="workspace-write"' --json </dev/null
}
cd "$trial/work"
turn=0
while IFS= read -r -d '' prompt; do
  turn=$((turn + 1))
  if [ $turn = 1 ]; then codex -o "$trial/answer$turn.md" "$prompt"
  else codex resume --last -o "$trial/answer$turn.md" "$prompt"
  fi >"$trial/turn$turn.jsonl" 2>"$trial/turn$turn.log"
  git add -AN
  git diff >"$trial/turn$turn.diff"
done < <(jq -j '.[] + "\u0000"' "$trial/turns.json")
