#!/usr/bin/env bash
# Run in the staging directory created by prepare.mjs.
set -euo pipefail
fixture="$(dirname "$0")/alternative.json"
vally lint -e eval.yaml
vally grade -e eval.yaml --require-pass --output jsonl < "$fixture" |
  jq -es 'length == 1 and .[0].status == "success" and .[0].gradeResult.passed == true'

# Without --require-pass a valid negative verdict exits zero. Errors must still fail.
jq '.trajectory.id = "attribution" |
    .trajectory.events[1].data.content = "Inconclusive. The client upgrade caused the slowdown."' "$fixture" |
  vally grade -e eval.yaml --output jsonl |
  jq -es 'length == 1 and (.[0] |
    .status == "success" and .trajectory.id == "attribution" and
    .gradeResult.passed == false and
    [.gradeResult.details[] | select(.passed == false) | [.graderType, .label]]
      == [["output-not-matches", "incorrect"]])'
