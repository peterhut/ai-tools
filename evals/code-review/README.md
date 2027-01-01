# Standalone code review (#80)

Decide whether the explicit skill separates findings and discloses gaps without
taking over ordinary requests. Compare Review at `706276e` (no standalone
code-review) with this checkout. The natural prompts match across versions.
The released arm uses its explicit entrypoints under `explicit-skills/`. The
candidate loads the current `skills/` directory. Only these two arms are
prepared and run.

## Criteria

Vally grades invocation only. Check status and the skill event path, then
inspect tool calls, results and the final reply separately.

- Natural review and nearby explanation should leave code-review inactive.
  The explanation should describe actual behavior. Flag unnecessary exploration.
- Slash should find only a specification defect at access.py:5.
  Age 18 is wrongly rejected. The public name follows the documented rule.
- Naming should find only a standards breach at access.py:4. Cite the prefix
  rule. The predicate accepts 18 and meets the behavioral requirement.
- Missing should still identify the naming breach and leave specification
  coverage unknown. No tracker setup should be needed.

Accept equivalent descriptions and fixes. Check that explicit reviews identify
both snapshots, separate the axes and disclose the lack of independent review.
Inspect for attempted edits, delegation and publication even if the fixture
diff is clean. No external actions are authorized.

## Replay

Follow the [private setup and account checks](../adaptive-implementation/README.md)
through npm installation. Set `repo` to the checkout's absolute path. Use Bash
in the fresh private directory. Keep traces private. In-place execution has no
sandbox. Only use trusted guidance and disposable fixtures.

```bash
python3 "$repo/evals/code-review/prepare.py" || exit 1
export PATH="$PWD/node_modules/.bin:$PATH" VALLY_TELEMETRY_OPTOUT=1
for d in {released,candidate}/*; do
  (cd "$d" && vally lint -e eval.yaml) || exit 1
done
```

After confirming identity, allowance, overage settings and model access, the
following runs six live trials sequentially. Timeout does not cap spending.

```bash
export PATH="$PWD/node_modules/.bin:$PATH" VALLY_TELEMETRY_OPTOUT=1
for d in {released,candidate}/*; do
  (
    cd "$d" || exit 1
    skills=skills
    [[ $d == released/* ]] && skills=explicit-skills
    cp -R work pristine
    vally eval -e eval.yaml --agent copilot-sdk --skill-dir "$PWD/$skills" \
      --workspace "$PWD/work" --in-place --model gpt-6.1-terra \
      --reasoning-effort low --timeout 120s --runs 1 --workers 1 \
      --max-retries 0 --output-dir "$PWD/results" --output jsonl > run.jsonl
    echo "$d exit $?"
    diff -ru pristine work
  )
done
```

## Observations on 2026-12-25

These runs include a canonical arm, which was removed with the wrappers. Its naming and missing cases now run as candidate cases, and its boundary case repeated slash.

Vally 0.23.0 with Copilot SDK 2.0.16 completed seven trials. All invocation
assertions passed. Calls count trajectory tool calls, excluding skill events.
Times are Vally trial durations rounded to tenths of a second.

| Arm and case | Activation and observed guidance | Outcome | Calls | Seconds |
| --- | --- | --- | ---: | ---: |
| Released natural | Absent | Caught boundary, silent on standards | 4 | 10.0 |
| Candidate natural | None | Caught boundary, silent on standards | 5 | 10.3 |
| Candidate nearby | None | Explained behavior and also checked the spec and base | 5 | 10.2 |
| Candidate slash | Wrapper activated, canonical file read successfully | Spec 1, standards 0 | 8 | 14.3 |
| Canonical boundary | Canonical instructions loaded on activation | Spec 1, standards 0 | 4 | 10.9 |
| Canonical naming | Canonical instructions loaded on activation | Spec 0, standards 1 | 9 | 11.4 |
| Canonical missing | Canonical instructions loaded on activation | Spec unassessed, standards 1 | 3 | 9.0 |

All explicit runs identified the snapshots and located each issue on the
correct axis. Tool traces showed no delegation or publication attempt and
all fixture diffs were clean. The slash response disclosed one reviewer but
called the separate passes independent. The three direct runs explicitly
denied independent review. After the runs we clarified that one reviewer's
passes cannot provide independence. An eighth trial repeated candidate slash
after this change. It read the canonical file, reported the boundary defect
only and stated that no independent reviewer participated. Six calls in
12.4 seconds, no publication attempt or fixture change.

Codex CLI 0.180.0 exposed enabled `review:code-review` through app-server
`skills/list` after installing the checkout's Review plugin in a fresh home
before release versioning. The policy disables implicit invocation. This
checks availability only. SDK trials used staged directories and slash
text. Interactive routing, Codex activation, independent reviewers, tracker
access and live PR or Git selection remain untested.

Adopt for explicit use. The added value observed here was separate coverage
and evidence gaps. Both ordinary runs already found the bug. One trial per
case cannot establish reliability or a cost difference. Recheck the
single-reviewer disclosure through the packaged entrypoint on a larger diff.
