# Evaluation controls for #83, slice 2a

[Decision report](FINDINGS.md) · [Protocol](PROTOCOL.md) · [Trial evidence](trials.csv)

Use this directory and its parent from the evidence PR together. Confirm
the plugin trees, parent stage.py and B/C bodies match main at 72be03e.
The [original study](../FINDINGS.md) and its recorder remain unchanged.

## Before running

Follow the [private Vally setup](../../adaptive-implementation/README.md)
with Node 22, Vally 0.23.0, Copilot SDK 2.0.16 and Python with PyYAML.
Check the active GitHub identity, included balance, overage settings,
models and CLI flags. Inspect trusted code first. Use a private, disposable
directory outside the checkout with no workspace secrets. No extra MCP
servers. The SDK executor disables hosted GitHub MCP by default. In-place
workspaces and prompt limits do not sandbox shell or network access.
Keep logs, answer packets, patches and key private.

Set s to the absolute path of this directory and put vally on PATH.
Run the following in a fresh private directory. Each wave depends on the
previous one. Inspect generated requests before running and check summaries
before continuing. One trial per invocation, six concurrent at most,
one worker each, 120 seconds, low effort, no retries.

```bash
set -eu
umask 077
mkdir temp
export TMPDIR="$PWD/temp" PYTHONDONTWRITEBYTECODE=1
python3 "$s/controls.py"
python3 "$s/prepare.py" >jobs
bash "$s/../run.sh" <jobs
python3 "$s/blind.py" jobs >answers1
for wave in change review continuation; do
  python3 "$s/chain.py" "$wave" >"$wave"
  bash "$s/../run.sh" <"$wave"
done
python3 "$s/blind.py" change review continuation >answers2
```

Give independent reviewers the same protocol and shuffled packets without
the key or traces. For the engineering packet supply the baseline billing
files too. Preserve ties. Review complete answers against the task before
examining actions, identities or effort. Inspect patches before executing
them. Then run the following from the staging directory.

```bash
python3 "$s/audit.py" jobs change review continuation >trials.csv
```

Check each private index against actual events including failed lookups,
compound commands and exit codes. Verify the last edit precedes the final
successful checks. Inspect the recorder log against attempted calls and
compare with the answer. The Vally grader only checks nonblank answers.
The separate recorder grader checks the entire event sequence. Recorder
state models serial invocations within one fixture. No external publication.

## Reading the evidence

IDs are random. Repeat starts at zero. Activation lists SDK skill events.
Views list paths in order with ! for failed tool results. Shell entries
give zero-based call position, exit code in brackets and first command
line. Inspect complete commands privately, especially pipelines and here
documents. Later is the coordinator exit for the parent Ledger check
(unit, integration and withheld assertions) or three exits for billing
(tests, acceptance and withheld). Missing later means no rerun planned.
Duration is trial milliseconds. Discovery and use require separate evidence.

For BILL-27 each session receives the same canonical skills from Development,
Core, Analysis, Knowledge, Review and Improvement. The SDK uses a combined
skill directory with identical shared files checked on copy. It bypasses
native plugin wrappers. Only B/C drop unlinked implementation phase files.
The reviewer gets the frozen patch, original tree and SHA-256 manifest
without implementer commentary. The recipient gets the reviewed files,
manifest and both answers with importer.py deliberately reverted. Compare
the manifest to actual files before crediting recovery. The harness arranges
fresh sessions. Subjects choose capabilities within each session.
