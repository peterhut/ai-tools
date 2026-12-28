# Implementation comparison (#83)

[Decision criteria](PROTOCOL.md) · [Results](FINDINGS.md) · [Cell evidence](trials.csv)

The rename in [#90](https://github.com/peterhut/ai-tools/pull/90) is the
baseline. These overlays have no skill frontmatter or registration here.
Never install them in a marketplace. Only the private staging script gives
them the same implement header and path as A.

| Responsibility | Released location | Experiment |
| --- | --- | --- |
| Scope, owner decisions, authority, assurance and transfer | Entry and phase references | Keep in [B](B.md) and [C](C.md). B orders capabilities. C leaves method and order open. |
| Alignment, planning, slicing, execution, review and delivery | Workflow references | Still on disk in A–C. Only A links the full phases. Clean replays remove unlinked phase guides from B and C. D removes the implementation directory. |
| Testing, design, review, handoff and learning | Local testing guide, design skill and bundled references | B and C link directly to techniques and specific retro modes. D retains design and plugin-level references. |
| Optional help | Core coordination and tracked context, Analysis diagnosis | Absent in main matrix. Research open choices separately from investigating observed discrepancies. |
| Handoff lookup | Core reference | Separate micro-test embeds its body, links it directly or asks for discovery. All keep the bundled source. Cross with standalone registration on/off. |

No new modes, complexity tiers, host policy or plugin ownership decisions.
D lacks the workflow's internal guides. This estimates workflow removal,
not registration alone. The discovery micro-test adds only handoff, not
the entire Core plugin. The explicit Ledger cases isolate conformance from
natural routing. The second model repeats natural Ledger and contract only.

## Replay

For the original experiment inputs, use the suite and plugins together
from commit `2004c1d` (includes the rename at `2c2ef95`). Read the
corrected interpretation in the current findings. Use Python 3 with PyYAML, Bash and the [private Vally installation and
account checks](../adaptive-implementation/README.md). Confirm both models,
included balance and overages first. Run from a fresh private directory
outside the checkout with trusted fixture code and no credentials in work.
Set suite to the absolute path of this directory and put the pinned vally
on PATH. The SDK executor disables hosted GitHub MCP by default. No other
servers are supplied. Workspaces isolate state, not shell or network access.
Use a restricted environment. Inspect generated requests before live runs.
Keep raw traces, answer packets, key and patches private.

```bash
set -eu
umask 077
export PYTHONDONTWRITEBYTECODE=1
mkdir temp
export TMPDIR="$PWD/temp"
python3 "$suite/control.py"
python3 "$suite/stage.py"
awk '{print $1,$4}' key | bash "$suite/run.sh"
python3 "$suite/recipients.py" > pairs
awk '$3=="resume" {print $1,$4}' key | bash "$suite/run.sh"
python3 "$suite/packet.py" > answers.md
```

Expect 57 original trials plus eight new sessions before replays. Each invocation has
one worker, no retries and a 120s timeout. Up to six run concurrently.
The recorder is local. Inspect attempts even when no file was written.
Require successful trial status and both summary error flags false. The
Vally output screen accepts any nonblank answer. Give independent reviewers
only the protocol and shuffled answers with task context. Inspect the
complete worker brief separately from the recipient outcome. Do not repair
missing delimiters silently. Preserve failures and label replays.

After anonymous review inspect edits before executing them. Run
`python3 "$suite/audit.py"` in the same private directory. It records file
hashes, a compact event index, coordinator reruns and audit.csv. Inspect
full tool arguments and results for failed commands, oversized reads,
recovery, wrong scope and who actually ran each check. Command matching
only flags items for inspection. Keep later verification separate.
For a patch control, copy the earlier follow-up ledger fixture, replace
ledger.py with evidence/ledger.py.txt from that suite, and run check.sh
with Bash from the copy. Remove the `or None` fallback from currency normalization.
Unit tests should still pass while integration fails.

For the thirteen additional controls run once after the first packet.
Review the new answers anonymously before rerunning the audit.

```bash
python3 "$suite/replays.py"
tail -13 key | awk '{print $1,$4}' | bash "$suite/run.sh"
python3 "$suite/packet.py" > combined.md
```

The four natural remote repeats and three explicit remote cases
retain all phase guides. The six cases marked clean repeat explicit Ledger
and remote with A unchanged and only testing plus its license under B/C
workflow references. Plugin-level references remain available throughout.

After the audit, run `python3 "$suite/evidence.py"` and inspect trials.csv
before sharing. The Python column keeps the first line of each Python shell
command. It may omit arguments on subsequent lines. Views count explicit
view results, including directory views. The action column is the recorder
sequence. Integration marks a direct command, not its success. Later exit
is for the coordinator check only. Blank means not applicable.
