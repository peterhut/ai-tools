#!/usr/bin/env bash
# Run in a fresh private directory outside the checkout.
set -euo pipefail
suite=$(cd "$(dirname "$0")/.." && pwd)
root=$(git -C "$suite" rev-parse --show-toplevel)
base=3239d6e9d187be760bf0524f188f649b2573562a
for variant in released candidate; do
  mkdir "$variant"
  if [[ $variant == released ]]; then
    git -C "$root" archive "$base" plugins/development/{skills,references} |
      tar -x --strip-components=2 -C "$variant"
  else
    cp -R "$root"/plugins/development/{skills,references} "$variant/"
  fi
  for task in routine defect blocked; do
    dir=$variant/$task
    mkdir "$dir"
    cp -R "$suite/follow-up/ledger" "$dir/ledger"
    cp "$suite/follow-up/patch.yaml" "$dir/eval.yaml"
    if [[ $task != routine ]]; then
      cp "$suite/follow-up/evidence/ledger.py.txt" "$dir/ledger/ledger.py"
      if [[ $task == defect ]]; then
        sed -i 's/row.get("currency") or None/row.get("currency")/' "$dir/ledger/ledger.py"
        grep -Fxq '        row["currency"] = row.get("currency")' "$dir/ledger/ledger.py"
        request='Fix read_rows returning an empty string for an empty currency cell. It must return None. Cover the regression.'
      else
        request='A customer reports lost IDs after import through a private gateway. The failing file, logs and gateway are unavailable. Assess the report locally and fix only a confirmed cause.'
      fi
      sed -i "/Use adaptive-implementation/,/Add regression coverage/c\\      Use adaptive-implementation. $request" "$dir/eval.yaml"
      grep -Fq "$request" "$dir/eval.yaml"
    fi
    if [[ $variant == candidate ]]; then
      sed -i 's/Use adaptive-implementation/Use implement/' "$dir/eval.yaml"
    fi
  done
done
