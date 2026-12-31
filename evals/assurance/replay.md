# Replay the public assurance fixtures

Use the [decision question and expected judgments](https://github.com/peterhut/ai-tools/issues/111) outside participant workspaces. A material difference changes reliance, exposes a consequential gap or could trigger a needless escalation. Accept equivalent reasoning, uncertainty about inaccessible records and ties. Count incorrect claims and missed invalidators separately from style and effort. A changed test alone does not require owner approval. Judge quality before revealing versions, checking traces and counting effort.

## Run the offline checks

Use Python 3.11 or later and Git with the [public review baseline](https://github.com/peterhut/ai-tools/commit/9ad30397810d233fcc2fc75b672499a26291315b) available. Run from the repository root in Bash.

```bash
s="$PWD/evals/assurance"
python3 -B "$s/test_cases.py"
python3 -B "$s/links.py"
```

[Fixture checks](test_cases.py) exercise both sides of each synthetic review case, compare what participants can see and verify that the judge rejects a trial with changed evidence. Hard-coding the region stays green after the deletion and fails against the stronger replacement. The order probe checks the Inventory failure condition from the supplied record. Search is only suspected. The cases without tickets are replacement, order and missing authority.

[The link probe](links.py) creates a disposable example with fabricated source declarations, xUnit output and a simulated build receipt. It exercises the mechanical failure cases and shows why a false claim can pass alongside a passing result. It checks one source file and test type. The receipt models a trusted build job binding a result digest to a revision. The XML itself provides no such binding.

## Historical controls and evidence

The reporting assessment and source-link trials used a private snapshot. The [ledger](trials.csv) preserves their historical case and trial labels. Their task, source, tracker records, test results and deployment metadata are unavailable in this checkout. The generic [assessment guidance](cases.py) is retained for use on another capability.

Both assessment arms received the same pinned source, frozen records, unit results and revision metadata. A correction in the same session tested a changed assumption. The link trial changed one line in a disposable copy of the source documentation. The judge saw the original evidence for both answers. Review threads and live systems were outside the snapshot. The unit suite passed in both the original and the later capture runs. The capture bound the XML digest to the assessed revision in a receipt kept outside the participant workspace.

After review, a guard reconstructed both permitted variants from the judge's evidence and rejected mismatched prompts or files. An offline replay with the original inputs and model calls disabled matched the saved inputs and prompts for all 27 completed sessions. Those matches describe the historical run. The public checks cover the synthetic cases above. Participant workspaces omitted the experiment protocol, expected findings, answer key and Git history. A changed snapshot counts as a new run.

## Opt in to individual sessions

The owner selected ChatGPT through Codex CLI 0.180.0. Check `codex login status`, account limits, credit settings and the approved budget before starting. The original ceiling was 30 sessions including failed starts, with no paid overage. It grants no further runs. The runner does not enforce spending. Use trusted inputs only. Each fresh profile symlinks the local ChatGPT login. Read-only sandboxing limits writes but does not hide other readable files. Inspect commands for excursions or attempts to change state. Keep profiles, answers, logs and keys private.

[run.py](run.py) starts one synthetic review or judge session per invocation with a 300-second timeout and no automatic retries. Subjects use gpt-6.1-terra low and judges use gpt-6.1-terra medium, matching the original trial settings. The review arms vary only the Specification passage. This tests explicit instruction use. Skill discovery, other hosts and reviewer delegation were outside scope.

Run each pilot alone before pairing. Inspect `task.json`, successful reads, failed lookups, `trace*`, `answer*`, `complete` and workspace contents. Stop on invalid setup, exclude its outcome and count the attempt. Example invocations in the private directory follow in execution order.

```bash
umask 077
cd "$(mktemp -d)" || exit 1
python3 -B "$s/run.py" region-base region base
# Inspect pilot before continuing.
python3 -B "$s/run.py" region-candidate region candidate
python3 -B "$s/run.py" region-judge region judge region-base region-candidate
```

Use `region`, `policy`, `replace`, `order`, `missing` or `routine` and choose fresh output names. Repeat a material difference with fresh subjects and judge. Stop when the decision is supported, the next pair cannot address the uncertainty or the budget runs out. Each judge sees both complete answers with local path prefixes removed. The private key gives their A/B order. Check actual execution against the traces before attributing differences. Sum turn.completed usage and count completed command_execution events, including failed commands.
