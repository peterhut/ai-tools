#!/bin/bash
# Run one staged trial through Codex with a fresh profile: run.sh released/none
# Uses the ChatGPT login in ~/.codex and counts against its allowance.
set -eu
trial=$(realpath "$1") home=$(mktemp -d)
trap 'unlink "$home/auth.json"; rm -rf "$home"' EXIT
cp -R "$trial/skills" "$home/skills"
[ ! -d "$trial/references" ] || cp -R "$trial/references" "$home/references"
ln -s "$(realpath "${CODEX_HOME:-$HOME/.codex}/auth.json")" "$home/auth.json"
codex() {
  env -i PATH="$PATH" HOME="$home" CODEX_HOME="$home" PYTHONDONTWRITEBYTECODE=1 timeout 600 codex exec "$@" \
    --skip-git-repo-check -m "${MODEL:-gpt-6.1-terra}" -c 'model_reasoning_effort="low"' --json </dev/null
}
jq -e 'length > 0 and all(.[]; type == "string" and length > 0)' "$trial/turns.json" >/dev/null
cd "$trial/work"
turn=0
while IFS= read -r -d '' prompt; do
  turn=$((turn + 1))
  if [ $turn = 1 ]; then codex -s workspace-write -o "$trial/answer$turn.md" "$prompt"
  else codex resume --last -o "$trial/answer$turn.md" "$prompt"
  fi >"$trial/turn$turn.jsonl" 2>"$trial/turn$turn.log"
done < <(jq -j '.[] + "\u0000"' "$trial/turns.json")
if [ -d .git ]; then
  git diff >"$trial/work.diff"
  git status --short >"$trial/work.status"
else ls -A >"$trial/work.status"; fi
