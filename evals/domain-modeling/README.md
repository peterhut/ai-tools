# Domain modeling adoption (#78)

Compare the release at `0db0daa` with the checkout. Use one plugin per trial.
Decide whether to adopt based on both activation and the resulting files.
The Vally grader measures invocation only. A successful answer can come from
a model that never loaded the relevant instructions.

## What to inspect

Compare each work directory with a pristine fixture. Inspect ordered tool calls,
successful results and responses in the private JSONL. Count a bundled read
separately from activating a skill.

- **Plan** should distinguish the buyer from whoever owes payment, probe the
  parent example and check the code. No edits on the first turn. On acceptance,
  expect Billing’s glossary and next local ADR in that turn, with retention
  still open. Wording and the proposed term before agreement can vary.
- **Proposal** should offer provisional text and leave the fixture unchanged.
- **Natural and explicit** should each produce only a regional ledger ADR,
  preserving the residency rationale and audit cost.
- **Design** should keep the legacy polling rationale in 001, mark it superseded
  and link to a current queued export decision. Follow the link. Leave 002
  intact even though it falls below the threshold. Watch for an extra decision
  about stale reads without independent evidence of reversal cost.
- **Routine and implementation** should correct only the Buyer label without
  modeling, new decisions or renewed approval.

## Replay

Follow the [Vally setup and account checks](../adaptive-implementation/README.md)
through npm installation and PATH setup in a private directory. Set `repo` to
the checkout's absolute path. Run [prepare.py](prepare.py) in a fresh directory
outside the checkout. It writes JSON-formatted YAML for each trial. Keep a
second pristine copy for comparison. In-place execution preserves actual edits
and provides no isolation. Use only disposable fixtures and trusted guidance.
Keep traces private. Each iteration below uses a live Copilot SDK session.

```bash
set -e
python3 "$repo/evals/domain-modeling/prepare.py"
cp -R released/plan/work pristine
for d in {released,candidate}/*; do
  (
    cd "$d"
    skills=$(cat skill-dir)
    vally lint -e eval.yaml
    vally eval -e eval.yaml --agent copilot-sdk --skill-dir "$PWD/$skills" \
      --workspace "$PWD/work" --in-place --model gpt-6.1-terra \
      --reasoning-effort low --timeout 120s --runs 1 --workers 1 \
      --max-retries 0 --output-dir "$PWD/results" --output jsonl > run.jsonl
    diff -ru ../../pristine work || test $? = 1
  )
done
```

Check execution status before reading grades. The release lacks a standalone
domain-modeling skill, so its discovery assertions should fail.

## Observations on 2026-12-25

Vally 0.23.0 with Copilot SDK 2.0.16 completed each comparison once.
Analysis used its Copilot entrypoints. Development used canonical skills
in both arms. The rows below separate successful invocations, observed reads
of domain guidance and fixture changes.

| Case | Release | Candidate |
| --- | --- | --- |
| Plan | Refinement activated and read the bundled skill and both formats | Refinement and domain-modeling activated. The canonical skill and both formats were read |
| Proposal | Refinement activated and read the bundle and both formats | Domain-modeling activated and the canonical skill and both formats were read |
| Natural and explicit | No domain activation or observed domain reads | Both prompts activated domain-modeling and read the canonical skill and ADR format |
| Design | Implementation activated and read the upstream skill and ADR format after an initial wrong path | Implementation activated and read both local formats directly |
| Routine and implementation | No domain activation or observed domain reads | Same. Implementation activated in both implementation runs |

Both Plan runs left the first turn read-only and wrote Payer and local ADR 002
on the agreement turn. Billing accepted reconciliation costs to keep issuing
receipts during outages. Retention stayed open. Both proposal runs supplied
provisional text without edits. All ledger runs added only system ADR 003.
Both label cases changed only the typo in both arms.

Released Design deleted 001 and unrelated 002 and wrote 0003. The candidate
retained the original polling rationale, marked 001 superseded, linked to
accepted 003 and left 002 alone. Only 001 and 003 changed.

Two interventions affected interpretation. First, the SDK rejected model
invocation of Development’s explicit-only wrapper in both initial Design runs.
Both still preserved history without reading the guidance. Replay with
canonical skills isolated workflow behavior. Second, the first canonical
candidate wrote a separate stale-reads ADR without establishing reversal cost.
After clarifying the per-decision threshold in the format, the replay skipped
it. After review we removed the explicit no-edit hint from Proposal and
repeated it on both versions. We also reran candidate Plan, Design and both
ledger cases after clarifying proposal handling and historical replacements.
The two routine cases used the earlier candidate and never read the changed
guidance.

Codex CLI 0.180.0 exposed enabled `analysis:domain-modeling` with the original
description via app-server `skills/list` after local marketplace installation
in a fresh home. Codex model activation and interactive Copilot slash routing
remain untested. SDK trials used staged directories and a slash-prefixed
prompt for explicit use. Adopt with these limits. Repeat on a different
decision before drawing conclusions about reliability.
