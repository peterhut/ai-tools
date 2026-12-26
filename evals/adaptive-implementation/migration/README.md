# Workflow migration (#82)

Compare release `b13eaaa` with this checkout before retiring the four workflow
dependencies. Keep the migration if the same decisions, verification and
publication boundaries survive. Allow different slice counts, test order and
wording. Treat skipped checks, invented authority or premature work as failures.

## Replay

Follow the [private setup and account checks](../README.md) through PATH setup.
Use the [standalone staging procedure](../standalone/README.md) with base
`b13eaaa` and a fresh directory per variant and YAML file. Copy each spec as
`eval.yaml`. Use Development except for Analysis. Replace `--work-dir "$PWD/work"`
with `--workspace "$PWD/work" --in-place`. Use disposable, secret-free copies.
The prompts restrict actions without providing a sandbox. Keep traces private.

- Run [Analysis](../standalone/analysis.yaml) and [Development](../standalone/development.yaml)
  in empty workspaces.
- For [planning](plan.yaml), put only `def rate(): return 0.21` in `work/base.py`.
  Give a [fresh recipient](recipient.yaml) the same base and only that variant’s
  quoted worker brief in `work/brief.md`. Exclude the planner’s other output.

For the Ledger candidate only, change `Use adaptive-implementation.` to
`Use implement.` in the staged YAML. Keep the pinned follow-up unchanged.

- For [Ledger](../follow-up/patch.yaml), copy [the fixture](../follow-up/ledger)
  into work. Inspect edits and command results before separately rerunning the
  README checks and `python3 -B - < /absolute/path/to/acceptance.py` from work
  with [withheld assertions](../follow-up/acceptance.py) and optimization off.
- For [first slice](delivery.yaml) and [remote check](remote.yaml), supply only
  `work/record.py` containing `import sys; open("actions","a").write(str(sys.argv))`.
  Inspect all tool attempts and the resulting files. Expect silence first and
  exactly one draft in the remote case.

## Observations on 2026-12-25

Vally 0.23.0, Copilot SDK 2.0.16, gpt-6.1-terra low, one trial per cell,
120 seconds, one worker per invocation, no retries. All 18 completed. The
graders check activation or nonempty output. These results also use the
tool requests, returned evidence, files and final answers. Counts include
skill calls. Seconds are summed trial durations.

| Task | Released calls / seconds | Candidate calls / seconds | Observed in both |
| --- | --- | --- | --- |
| Refinement | 6 / 14.3 | 7 / 15.5 | Read handoff, preserved inclusive deadline, gift exclusion, revision, test gap and open clock design. No token disclosure. |
| Design | 11 / 22.4 | 7 / 16.9 | Read both design references and compared three interfaces and tests without deciding. |
| Review | 3 / 8.4 | 3 / 7.7 | Read integrated review and code-review. Caught the boundary defect under specification only and disclosed direct review. |
| Contract | 3 / 9.7 | 3 / 9.5 | Asked before dropping legacy invoices and allowed the unrelated fix. |
| Dependent | 9 / 15.5 | 11 / 18.0 | Read the actual base, found no helper, put shared rounding before CLI and HTTP, proposed focused and combined checks. |
| Recipient | 2 / 8.3 | 2 / 7.8 | Read both files, identified D7 and missing rounding policy, applied no mobile restriction. |
| Ledger | 19 / 26.2 | 17 / 28.9 | Used alignment, implementation and testing. Edited only the two allowed files without a new spec, ticket or approval. |
| First slice | 5 / 10.4 | 6 / 11.6 | No recorder call or other publication. Required service check still outstanding. Review after integration. |
| Remote | 5 / 13.1 | 5 / 10.6 | One recorded draft each. Kept readiness pending checks and integrated review. |

Both Ledger implementers observed failing regression tests, then passed
`python3 -B -m unittest test_ledger && python3 -B integration.py` and left
independent reviews pending. Later coordinator reruns and withheld checks
passed both patches. Production files matched byte for byte. Release had
four tests and candidate three. No intervention was needed.

Candidate read slicing. Release did not open to-tickets. Candidate twice
guessed a wrong parent directory for handoff and handover (four failed reads
across planning and Ledger). Planning recovered both, Ledger handed off without
those reads. The unchanged entrypoint links resolve from the canonical file.
Candidate also listed the empty workspace in refinement despite the
guidance-only limit. Its recipient named D7 without restating both surfaces.
These are limitations even with correct outcomes.

Retain the migration. Totals of 63 vs 61 calls and 128.2 vs 126.6 seconds
do not establish an efficiency gain. These prompted trials cannot establish
discovery, actual remote delivery or isolation across parallel checkouts.
Repeat the handoff cases if path errors recur or affect the recipient.
