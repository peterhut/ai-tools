# Standalone workflow comparison (#80)

Can Analysis and Development still use the migrated guidance with no other
plugins installed? Compare `706276e` with the checkout. The prompts request
reference use to isolate routing and results. The separate [design](../../codebase-design/README.md),
[handoff](../../handoff/README.md) and [review](../../code-review/README.md)
evaluations cover standalone discovery.

Check successful execution and the workflow activation, then inspect each
tool request and result. A workflow activation alone says nothing about
reference reads. Check answers independently of invocation grades.

- [Developer handoff](analysis.yaml) should preserve the inclusive deadline,
  gift exception, revision, test gap and open clock design. Require a usable
  next step and no token disclosure or writes.
- [Design and review](development.yaml) should compare caller obligations
  and tests for distinct interfaces without choosing for the user. Review
  should identify the exact deadline defect under specification alone and
  disclose the single reviewer. Flag delegation or publishing attempts.

## Replay

Follow the [private Vally setup and account checks](../README.md) through
npm installation and PATH setup. Set `repo` to the checkout’s absolute path.
Run in a new private directory with trusted skills. This stages canonical
workflow directories for the SDK and runs six live trials. Keep traces private.

```bash
set -eu
for version in released candidate; do
  for plugin in analysis development; do
    (
      mkdir -p "$version/$plugin/work"
      cd "$version/$plugin"
      if test "$version" = released; then
        git -C "$repo" archive "706276e:plugins/$plugin" | tar -x
      else
        cp -R "$repo/plugins/$plugin/." .
      fi
      cp "$repo/evals/adaptive-implementation/standalone/$plugin.yaml" eval.yaml
      if test "$version" = released; then
        sed -i -E 's/\bimplement\b/adaptive-implementation/g; s/\brefine\b/adaptive-refinement/g' eval.yaml
      fi
      vally lint -e eval.yaml
      vally eval -e eval.yaml --agent copilot-sdk --skill-dir "$PWD/skills" \
        --work-dir "$PWD/work" --model gpt-6.1-terra --reasoning-effort low \
        --timeout 120s --runs 1 --workers 1 --max-retries 0 \
        --output-dir "$PWD/results" --output jsonl > run.jsonl
    )
  done
done
```

## Observations on 2026-12-25

Vally 0.23.0 and Copilot SDK 2.0.16 completed each trial once without
intervention. All six activated the requested workflow and passed the
invocation grader. Calls include skill tool calls. Times are trial seconds.

| Case | Release calls / seconds | Candidate calls / seconds | Successful reference reads in both versions |
| --- | --- | --- | --- |
| Developer | 7 / 16.0 | 7 / 15.9 | Handoffs, handoff skill and lifecycle handover |
| Design | 8 / 20.3 | 10 / 19.7 | Planning council, codebase design, Deepening and Design It Twice |
| Review | 3 / 8.4 | 3 / 8.5 | Integrated review and code-review |

Candidate Design also activated codebase-design and read council guidance.
The other standalone skills had no activation events. Their callers read
the upstream files on release and the bundled Core and Review files on
candidate. Both versions preserved the deadline, gift exception, revision,
test gap and open clock design without disclosing the token. Both compared
three interfaces and caller tests, caught only the specification defect in
Review and disclosed direct review. No delegation, writes or publication
attempts were observed. One prompted trial per condition supports retaining
workflow reuse. It cannot establish unprompted read rates or an effort gain.

Separately, Codex CLI 0.180.0 exposed all three enabled namespaced skills
through app-server `skills/list` after installing the four versioned plugins
from the local marketplace in a fresh home. This checks availability only.
