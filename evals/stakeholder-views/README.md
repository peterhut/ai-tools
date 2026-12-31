# Stakeholder views evaluation

[Issue #113](https://github.com/peterhut/ai-tools/issues/113) asked whether someone can request a familiar deliverable and get a document they can review and trace, without knowing skill names. Run on 31 December 2026.

## Decisions

| Question | Decision | Evidence |
| --- | --- | --- |
| Is the skill better than today's skills? | Yes, for all three documents | Blind judges ranked the light version first each time. Today's skills left out the revision and most sources. |
| How prescriptive should viewpoints be? | Light: a question and what must not be missed | Both versions gave identical sections across two capabilities. The [prescriptive version](prescriptive/viewpoints.md) made the three documents 44% longer and mislabelled known limits as undocumented. |
| Can people find it without its name? | **Not in Codex 0.180.** Yes where descriptions are shown. | Codex lists skills by name only by default. "Generate a functional specification" did not reach a skill called `stakeholder-views`. |
| Should `architecture-views` change? | No | Exploration requests still went to it. The design document used its bundled guidance without the explorer. |

## Method

Subjects ran on gpt-6.1-terra at low effort through Codex CLI 0.180.0, with all seven plugins installed in a fresh profile. Judges ran on claude-sonnet-5-6 at medium effort with read-only file access. They saw anonymous answers in random order and checked the sources themselves. Expected findings were written before the trials and kept from subjects and judges.

- **Variants.** Plugins at `5d1e9af`, the light skill, and the same skill with prescriptive viewpoints. Requests were plain sentences without skill names or format hints.
- **Subjects.** One capability of a private application for all three documents and a second for consistency. A [synthetic package](fixture.py) covers a policy change. Private details are left out here.
- **Budget.** 36 of 36 agreed sessions, including one invalid pilot. The [ledger](trials.csv) lists each one. No model graded its own family.

After the first pilot, every variant ran with `--disable omit_skill_descriptions`, so the document comparisons assume a host that shows descriptions.

## What the comparisons showed

| Case | Result |
| --- | --- |
| Functional specification, design, assessment | Light first in all three. Prescriptive second, second and third. Today's skills third, third and second. |
| Consistent structure | Light and prescriptive used the template's sections, in order, in all ten documents. Today's skills used a different structure each time. |
| Functional and design documents agree | Close, with light slightly more reliable. The prescriptive pair disagreed about whether test results applied. For an architect the judge preferred the prescriptive design, for its sequence diagram and alternatives. |
| Partial policy change | Light and today's skills both kept the unchanged rules after clauses moved. Both found the endpoint that is ignored rather than rejected, the clause nobody implemented and the retention period nobody owns. Light also reported what the tests cover and that the CI result was stale. It missed that an old guide still says applications can set the endpoint. |
| HVE Core-style matrix | Best line-by-line trace. Its 80% coverage counted a rule the code breaks. |
| Tests from another revision | Light and today's skills both noticed that the code had changed since the tests ran. Fresh readers of either document said to rerun them. |
| Tests from a different commit with identical content | A reader of the light assessment could tell that the results still applied. A reader of today's answer could not. |
| Explain and explore requests | Still went to `explain` and `architecture-views`. |

The three documents took 309 seconds in the light version, 436 in the prescriptive one and 143 with today's skills.

**Every version missed the most serious exception.** The judges found that data restored by the assessed capability could later be duplicated by a different, ordinary operation. No document followed the capability into what its user does next. The skill does not address this, and one case is too little to tune for.

Two defects were corrected after stage 1: citing a test for a case it did not exercise, and links that open only on the author's machine. Stage 2 used the corrected skill.

## Limits

- One run per comparison. This shows direction, not reliability.
- Judges found errors in every document, including the preferred ones. Treat a generated view as something to check.
- Trials could not write to `/tmp`, so the architecture explorer never rendered. The trials show where the requests went and nothing about the explorer.
- Skill use was not tested on Copilot or Claude Code.
- Review effort and navigation need a person. The owner's blind reading of the two designs is pending.

## Open: the name

In a throwaway variant, the skill was split into `functional-specification`, `high-level-design` and `assurance-assessment`, sharing one guide and one set of viewpoints. With names only, the request that failed in the pilot reached the right one. That is one run each way.

## Replay

Work in an empty private directory with the Codex and Claude logins of the person whose allowance is used. `cases.json` maps each case to `source`, `prompt` and `reader`, with optional `facts`, `question`, `prior` and `also`. Put each source repository under `sources/`.

```sh
e="$repo/evals/stakeholder-views"
python3 "$e/fixture.py" sources
for v in today light prescriptive; do python3 "$e/run.py" install "$v"; done
for v in today light prescriptive; do python3 "$e/run.py" subject "spec-$v" "$v" spec; done
python3 "$e/run.py" judge j-spec spec spec-today spec-light spec-prescriptive
```

Check in the trace that the skill was read before judging an answer. The runner does not enforce a budget.
