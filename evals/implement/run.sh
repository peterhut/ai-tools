#!/bin/bash
# From the private staging directory. Input lines contain the token and model.
set -eu
export VALLY_TELEMETRY_OPTOUT=1
run_cell() (
    set -eu
    cd "$1"
    test ! -e run.jsonl
    # shellcheck disable=SC2094 # `lint` is a subcommand here, not the output file.
    vally lint -e eval.yaml >lint
    vally eval -e eval.yaml --agent copilot-sdk --skill-dir "$PWD/skills" \
      --workspace "$PWD/work" --in-place --model "$2" --reasoning-effort low \
      --timeout 120s --runs 1 --workers 1 --max-retries 0 \
      --output-dir "$PWD/results" --output jsonl >run.jsonl 2>log
)
export -f run_cell
xargs -P6 -n2 bash -c 'run_cell "$1" "$2"' _
