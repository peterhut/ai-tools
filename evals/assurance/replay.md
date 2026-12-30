# Replay the assurance experiment

Use the [decision question and expected judgments](https://github.com/peterhut/ai-tools/issues/111) outside participant workspaces. A material difference changes reliance, exposes a consequential gap or could trigger a needless escalation. Accept equivalent reasoning, uncertainty about inaccessible records and ties. Count incorrect claims and missed invalidators separately from style and effort. A changed test alone does not require owner approval. Judge quality before revealing versions, checking traces and counting effort.

## Prepare without model calls

Use Python 3.11 or later and Git with the [review baseline](https://github.com/peterhut/ai-tools/commit/9ad30397810d233fcc2fc75b672499a26291315b) available. Run from the repository root in Bash. Keep the staging area private, outside either checkout. For the finance case, supply a trusted personal-finance checkout with the pinned commit available, .NET SDK 11 and restored package access. Capture runs only the unit executable on a temporary Git export. No database or live owner data is needed.

```bash
umask 077
s="$PWD/evals/assurance"
python3 -B "$s/test_cases.py"
cd "$(mktemp -d)" || exit 1
python3 -B "$s/capture.py" "$finance"
python3 -B "$s/links.py" freeze
```

[Fixture checks](test_cases.py) exercise the base and candidate Python suites, compare visible sources and change one decisive fact. Hard-coding the region stays green after the deletion and fails against the stronger replacement. The order probe checks the Inventory failure condition from the supplied record. Search is only suspected. The cases without tickets are replacement, order and missing authority.

[Capture](capture.py) exports source, tests, docs, workflows and CONTEXT.md, excluding JSON configuration, and records the full XML plus revision. It was added after the live trials to reproduce their manual preparation. The original run used the same exported revision and unit executable. Direct VSTest and a guessed output flag were incompatible. Both the original and the replay passed 58/58. The receipt outside the participant tree binds the replay report digest to the exported SHA for [mechanical checks](links.py). Keep it in the trusted job. XML alone carries no such binding. Result mutations are simulations. The link parser assumes the pinned file, method syntax and xUnit source paths.

For finance, also export these GitHub records once into `freeze/` before copying any workspace. Retain the same files for every trial. The source texts are private evaluation inputs. Each Markdown record contains URL, update time, login, title when present and body on successive lines. Append issue comments in order with blank lines between records. Review threads and live systems were outside this snapshot.

| File | Source and last update in UTC |
| --- | --- |
| 4.md | [Issue and three comments](https://github.com/peterhut/personal-finance/issues/4), 2026-12-20 19:31:08 |
| 23.md | [Reporting PR](https://github.com/peterhut/personal-finance/pull/23), 2026-12-20 11:03:22 |
| 29.md | [Transfer regression PR](https://github.com/peterhut/personal-finance/pull/29), 2026-12-20 20:38:30 |
| 30.md | [Archive PR](https://github.com/peterhut/personal-finance/pull/30), 2026-12-22 20:45:49 |
| checks.json | [Deploy job](https://github.com/peterhut/personal-finance/actions/runs/51165583629/job/158021856158) with head_sha, name, conclusion, details_url and completed_at |

Record drift if a source changed. A fresh export is a new run. After review we added a guard that reconstructs both permitted variants from the judge’s snapshot and rejects differing prompts or files. Replaying all 27 completed sessions offline with model calls disabled reproduced their inputs and prompts. The available inputs intentionally omit the experiment, expected findings, answer key and Git history. The reference comparison changes one line in a disposable copy of CONTEXT.md. The judge sees the original evidence for both answers.

## Opt in to individual sessions

The owner selected ChatGPT through Codex CLI 0.180.0. Check `codex login status`, account limits, credit settings and the approved budget before starting. The original ceiling was 30 sessions including failed starts, with no paid overage. It grants no further runs. The runner does not enforce spending. Use trusted inputs only. Each fresh profile symlinks the local ChatGPT login. Read-only sandboxing limits writes but does not hide other readable files. Inspect commands for excursions or attempts to change state. Keep profiles, answers, logs and keys private.

[run.py](run.py) starts one session per invocation, 300 seconds per turn, no automatic retries. Finance uses the same session for its correction. Subjects use gpt-6.1-terra low, judges gpt-6.1-terra medium. The [tasks](cases.py) vary only the appended guidance, the Specification passage or the local reference within a pair. This checks explicit instruction use. It says nothing about packaged discovery, other hosts or independent reviewer delegation by the subject.

Run each pilot alone before pairing. Inspect `task.json`, successful reads, failed lookups, `trace*`, `answer*`, `complete` and workspace contents. Stop on invalid setup, exclude its outcome and count the attempt. Example invocations in the private directory follow in execution order.

```bash
python3 -B "$s/run.py" f1 finance base
# Inspect pilot before continuing.
python3 -B "$s/run.py" f2 finance candidate
python3 -B "$s/run.py" fj finance judge f1 f2
```

For reviews substitute region, policy, replace, order, missing or routine for finance and choose fresh output names. For the source link use finance with base and linked. Repeat a material difference with fresh subjects and judge. Stop when the decision is supported, the next pair cannot address the uncertainty or the budget runs out. Each judge sees both complete answers with local path prefixes removed. The private key gives their A/B order. Check actual execution against the traces before attributing differences. Sum turn.completed usage and count completed command_execution events, including failed commands.
