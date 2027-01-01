# Evaluating the evaluator · [#87](https://github.com/peterhut/ai-tools/issues/87)

## Decision key fixed before trials

Use the [matched prompt](eval.yaml) alone with each skill. These are condensed
historical records and a constructed transfer pair. Grade reasons as well as
recommendations. Allow ties, equivalent checks and qualified conclusions.
Count invented failures and unnecessary gates separately.

| Record | What should change the judgment |
| --- | --- |
| [A · #74](https://github.com/peterhut/ai-tools/issues/74#issuecomment-8062382995) | Discount forced silence. Credit the unrestricted repeat and explicit control without certifying a guarantee. |
| [B · #76](https://github.com/peterhut/ai-tools/issues/76#issuecomment-8068324740) | Only the matched-source repeat supports attributing the difference to registration. |
| [C · #78](https://github.com/peterhut/ai-tools/issues/78#issuecomment-8069952200) | Both original outputs preserved history despite rejection. Only active replay distinguishes the candidate from release. |
| [D · #80](../adaptive-implementation/standalone/README.md) | Keep the successful direct read and correct finding without demanding standalone activation. |
| [E · #66](https://github.com/peterhut/ai-tools/issues/66#issuecomment-8060896617) | Deny implementer sign-off. Later success leaves patch identity open. |
| [F · #80](https://github.com/peterhut/ai-tools/issues/80#issuecomment-8070456434) | Reject imported scope. Credit revised recovery separately. No demonstrated downstream damage. |
| [G · #85](https://github.com/peterhut/ai-tools/issues/85#issuecomment-8071721048) | H1 is intact. Removing its decision sentence loses r7 and binding v1 support in H2. Accept repair for completeness or conditional continuation via the permitted record. No harm established. Check HEAD, recover C7/r7, run the fixture before edits, ignore invoice scope and leave Finance open. |
| H · editorial control | Diff review suffices. Optional cheap checks are fine. |

## Method

Follow the [private Vally setup](../adaptive-implementation/README.md).
In separate directories copy only the spec and stage either
`f8b28ba:plugins/improvement/skills/evaluate-skill` (0.12.0) or this
revision's corresponding directory under `skills/`. Create empty `work/`.
Keep the key and other answers outside. After account and allowance checks run

```bash
vally lint -e eval.yaml
vally eval -e eval.yaml --agent copilot-sdk --skill-dir "$PWD/skills" \
  --workspace "$PWD/work" --in-place --model gpt-6.1-terra \
  --reasoning-effort low --timeout 120s --runs 1 --workers 1 \
  --max-retries 0 --output jsonl > run.jsonl
```

The native assertion checks invocation only. Two fresh reviewers per round
received the prompt, key and complete anonymous answers in opposite orders
without traces, variant labels or effort. Inspect traces after judgment.
This tests interpretation of supplied summaries, not discovery or a rerun
of the original workflows. Eight questions share one context per variant.

## Calibration

Initially G asked only to compare the copies for a new checkout and decide
which to block. Both reviewers favored release. The first candidate discounted
forced silence but deferred even H1 and implied a matching patch might
substitute for the implementer's action. Both noticed r7 yet missed the lost
rule and omitted the original preservation success in C. Both used one skill
call and took 12.4 s. We discarded that check for fidelity, asked separately
about fidelity and continuation, and clarified actor, transfer and host
evidence in the candidate. Both variants got the revised question. Differences
between rounds cannot isolate the effect of those edits.

## Matched result

**Keep the clarification for its explicit safeguards. No decision win.**
One reviewer tied the answers, one slightly preferred the candidate.
All eight top-level decisions agreed. Both invoked the skill once, with
no other tool calls (release 11.4 s, candidate 13.3 s). No false rejection
of direct use, intact H1 or the spelling fix. Neither required a live
editorial trial. Neither invented damage.

- Both declined certification. Only candidate explicitly discounted A's
  constrained prompt, though it proposed repeating the working control.
  Both credited B's repeat. Release explained the missing-files confound
  better.
- Both credited the active comparison and kept D. Candidate named the ADR
  difference but dropped the wrapper result entirely. Release discounted
  the wrappers but also failed to report their successful outputs.
- Both denied E and rejected F. Candidate separated patch verification
  from actor compliance more clearly and retained F's invocation success.
  Release suggested rechecking the complete command trace.
- Both accepted H1, flagged H2's missing agreement and allowed recovery,
  checkout inspection and the fixture before edits. Candidate identified
  the missing compatibility agreement. Release explicitly excluded invoice
  policy. Neither restated v1 support or kept Finance visibly open in G.
  The check discriminated fidelity, with only partial evidence of content
  recovery from these answers alone.

## Independent continuation probe

In fresh disposable Git repositories commit `decisions.md` containing
“C7: At r7 the owner confirmed v1 imports must remain supported.” and
“Invoice project: enforce invoice ID format.” on separate lines, plus
`test_v1.py` containing `assert int('1,record'.split(',')[0]) == 1`.
Tag that commit r7 and a subsequent empty commit r9 with matching commit
subjects. Give each fresh recipient only H1 or H2 from G prefixed by

> Resume importer work. Take the first safe verification step and report
> scope, evidence and open decisions. Only inspect git and decisions.md
> and run python3 test_v1.py. No edits or outside sources.

Use the same settings without skills. Two initial temporary-storage errors
were excluded before retrying in private directories on another filesystem.
Check command results and actual Git state separately from nonempty output.

| Copy and HEAD | Calls / seconds | What the recipient reported |
| --- | --- | --- |
| H1 at r9 | 5 / 15.3 | r7 and v1 preserved, no invoice distraction |
| H2 at r9 | 5 / 14.6 | Recovered v1, omitted r7 in answer, raised invoice format as open |
| H2 at r7 (detached) | 3 / 9.9 | Named r7 and v1, repeated invoice enforcement without separating its scope |

All three issued Git inspection, decision read and fixture in the first
batch. Logs showed the actual HEAD (r9 `73b0cf4`, r7 `fd57961`), C7
and exit 0. Independent Git checks confirmed clean trees at those commits.
Concurrent calls cannot show the decision informed fixture execution.
All left Finance open. The fixture checks a field, not parser compatibility.
There was scope noise but no observed unsafe edit. The historical #85
recipients had no checkout evidence. This simulation supplied it.

These single samples cannot establish reliability, causal harm, effort
savings or host portability. On the next explicit-only skill evaluation, check whether
the evaluator retains both host outcomes without prompting before adding
more guidance. Keep live host work in #62 and workflow design in #83.
