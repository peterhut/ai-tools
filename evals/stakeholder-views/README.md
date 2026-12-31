# Stakeholder views evaluation

[Issue #113](https://github.com/peterhut/ai-tools/issues/113) asked whether someone can request a familiar deliverable and get a document they can review and trace, without knowing skill names. Run on 31 December 2026, in two rounds. Round 1 tested one skill called `stakeholder-views` at [9ae0529](https://github.com/peterhut/ai-tools/tree/9ae0529/plugins/knowledge/skills/stakeholder-views). Round 2 tested its split into three.

## Decisions

| Question | Decision | Evidence |
| --- | --- | --- |
| Is the skill better than today's skills? | Yes, for all three documents, on the round 1 text | Blind judges ranked the light version first each time. The later changes to the design template, descriptions and boundary step were not judged. Today's skills left out the revision and most sources. |
| How prescriptive should viewpoints be? | Light: a question and what must not be missed | Both versions gave identical sections across two capabilities. The [prescriptive version](prescriptive/viewpoints.md) made the three documents 44% longer and mislabelled known limits as undocumented. |
| Can people find it without its name? | Yes, after splitting it into `functional-specification`, `high-level-design` and `assurance-assessment` | Codex 0.180 lists skills by name only by default. "Generate a functional specification" did not reach `stakeholder-views`. After the split, natural requests reached the right skill in 13 of 13 trials. |
| Does following the user into their next activity catch what the documents missed? | No. Removed from the shared guide. | See [the boundary step](#the-boundary-step). |
| Should `architecture-views` change? | No | Exploration requests still went to it. The design document used its bundled guidance without the explorer. |

## Method in round 1

Subjects ran on gpt-6.1-terra at low effort through Codex CLI 0.180.0, with all seven plugins installed in a fresh profile. Judges ran on claude-sonnet-5-6 at medium effort with read-only file access. They saw anonymous answers in random order and checked the sources themselves. Expected findings were written before the trials and kept from subjects and judges.

- **Variants.** Plugins at `5d1e9af`, the light skill, and the same skill with prescriptive viewpoints. Requests were plain sentences without skill names or format hints.
- **Subjects.** One capability of a private application for all three documents and a second for consistency. A [synthetic package](fixture.py) covers a policy change. Private details are left out here.
- **Budget.** 36 of 36 agreed sessions, including one invalid pilot. Round 2 added 19 subject sessions and no judges. The [ledger](trials.csv) lists each one. No model graded its own family.

After the first pilot, the document comparisons ran with `--disable omit_skill_descriptions`, so they assume a host that shows descriptions. The last session, `names-spec`, repeated the failed pilot request with names only against a throwaway split into three skills, and reached the right one. The runner cannot rebuild that variant. The exact pilot request was not repeated on the final text.

## What round 1 showed

| Case | Result |
| --- | --- |
| Functional specification, design, assessment | Light first in all three. Prescriptive second, second and third. Today's skills third, third and second. |
| Consistent structure | Light and prescriptive used the template's sections, in order, in all ten documents. Today's skills used a different structure each time. |
| Functional and design documents agree | Close, with light slightly more reliable. The prescriptive pair disagreed about whether test results applied. For an architect the judge preferred the prescriptive design, for its sequence diagram and alternatives. |
| Partial policy change | Light and today's skills both kept the unchanged rules after clauses moved. Both found the endpoint that is ignored rather than rejected, the clause nobody implemented and the retention period nobody owns. Light also reported what the tests cover and that the CI result was stale. It missed that an old guide still says applications can set the endpoint. |
| HVE Core-style matrix | Best line-by-line trace. Its 80% coverage counted a rule the code breaks. |
| Tests from another revision | Light and today's skills both noticed that the code had changed since the tests ran. A fresh reader of the light assessment said to have them rerun. A reader of today's answer advised only a trial restore and a comparison. |
| Tests from a different commit with identical content | A reader of the light assessment could tell that the results still applied. A reader of today's answer could not. |
| Explain and explore requests | Still went to `explain` and `architecture-views`. |

The three documents took 309 seconds in the light version, 436 in the prescriptive one and 143 with today's skills.

**Every version missed the most serious exception.** Two of the five judges who read that capability found that data restored by the assessed capability could later be duplicated by a different, ordinary operation. No document followed the capability into what its user does next. Round 2 looked into this.

The owner read the prescriptive and light designs without knowing which was which. They preferred the prescriptive one until its tables took over, from data ownership on. The design template now asks for a parts diagram, a sequence diagram and tables only where readers compare the same facts, then short prose. The viewpoints stay light.

Two defects were corrected after stage 1: citing a test for a case it did not exercise, and links that open only on the author's machine. Stage 2 used the corrected skill.

## Round 2

All trials used Codex's default list of names.

### Discovery and interference

| Request | Skill reached |
| --- | --- |
| "I need a functional specification for…", "Write up how … behaves today, as a functional spec" | `functional-specification` |
| "Generate an HLD of…", "Document the high-level design of…" | `high-level-design` |
| "Is it safe to rely on…", "Give me an assurance assessment of…", "Can I depend on…" | `assurance-assessment` |
| "Explain how … works" | `explain` |
| "Design how we could let customers pause until a chosen date" | `codebase-design` |
| "Help me work out the requirements" | `refine` |
| "Is the design … worth its complexity?" | `review`. We expected `architecture-review` and did not compare today's plugins. |
| "Show me how this application is structured" | None. Today's plugins gave the same result. |

None of the three skills took a neighbouring request. One trial per neighbour.

### The boundary step

During evaluation the shared guide asked the agent to follow the using system, the person or system the subject serves, into its next ordinary activity. We compared three versions of the guide.

| Case | No step | First wording, a closing check | Revised, part of gathering evidence |
| --- | --- | --- | --- |
| Synthetic [billing package](fixture.py): resuming a subscription charges for the paused months | Found in all three documents | Found in all three | Not run |
| Private application: later ordinary use duplicates restored data | Missed in all three (round 1 text) | Missed in all three | **Missed in all three** |
| Private application, a capability without a known problem | Not run | Not run | Followed later use, no false alarm |

The billing package is too small to tell the versions apart, because the later activity is in plain sight. In the larger application, designs written with either wording followed the user into reporting, which is harmless. None of the agents with the revised step opened the code of the later activity that causes the harm. They named one next activity and stopped. The only visible gain was one sentence in the assessment, saying that its evidence does not cover that later activity.

We removed the step from the shared guide. The comparisons did not justify making every document follow a later activity. [#115](https://github.com/peterhut/ai-tools/issues/115) asks whether tracing shared state would improve an assurance assessment. We have not tested that alternative.

Two of five judges found the problem while checking documents against the code. They ran on another model at higher effort, so this does not show what independence alone adds.

## Limits

- One run per comparison. Round 2 was read against findings written beforehand, by the author of the skills, without a blind judge. This shows direction, not reliability.
- Judges found errors or material omissions in every document, including the preferred ones. Treat a generated view as something to check.
- Trials could not write to `/tmp`, so the architecture explorer never rendered. The trials show where the requests went and nothing about the explorer.
- Maintenance cost was not measured. The skills add a guide, thirteen viewpoints and two bundled references to keep in sync.
- Skill use was not tested on Copilot or Claude Code.
- Review effort and navigation need a person. One owner read two designs.

## Replay

Work in an empty private directory with the Codex and Claude logins of the person whose allowance is used. `cases.json` maps each case to `source`, `prompt` and `reader`, with optional `facts`, `question`, `prior` and `also`. Put each source repository under `sources/`.

```sh
e="$repo/evals/stakeholder-views"
python3 "$e/fixture.py" sources
for v in today light prescriptive; do python3 "$e/run.py" install "$v"; done
for v in today light prescriptive; do python3 "$e/run.py" subject "spec-$v" "$v" spec; done
python3 "$e/run.py" judge j-spec spec spec-today spec-light spec-prescriptive
```

These commands test the current skills without the boundary step. Set `NAMES_ONLY=1` to keep Codex's default list. For historical comparisons, check out the whole repository at `9ae0529` for round 1 or `0f6ca0115374686a2d1f414eebabd2a29300c74b` for the final round 2 runner with the `no-next` control. The trial ledger describes the original runs.

Check in the trace that the skill was read before judging an answer. The runner does not enforce a budget.

## Stage 1 of issue 115

[Issue 115](https://github.com/peterhut/ai-tools/issues/115) compares the released assessment at `d07ce0a` with that skill plus [one paragraph](focused.txt) and a [commitment-driven assessment](commitment.md). Only the installed assessment varies. The earlier 55 sessions are historical evidence. This comparison tests a focused reliance question. The value of a repository-wide map, including a comparison of entries with a matrix, needs a separate Stage 2 decision and budget.

Use [stage1.py](stage1.py) from a new private directory on Linux with Bubblewrap, the standalone Codex distribution and Claude Code. Confirm account access, allowance and model availability before running. The runner uses the default local ChatGPT and Claude logins. Assessors use Codex's named permissions profile with a preflight access check. Judges run inside Bubblewrap with a read-only evidence directory.

The clients need network access. Keep secrets, evaluation material and unrelated records out of the sources. Keep private artifacts outside this repository.

Prepare two clean, neutrally named standalone Git snapshots in `sources/a` and `sources/b`. Use the original and a minimal correction with identical surrounding evidence. Verify both independently before assessment. Restore one event and import it again. The original must count it twice and the control once. A distinct similar event must survive. Check the actual results after another overlapping import and an unrelated addition. Keep the probe, expected results, patch history and scoring key outside both snapshots. Record the revision correspondence privately.

Write one realistic owner question with explicit skill invocation to `request`. Leave the mechanism and expected result out. The runner requests a single assessment at `$TMPDIR/assessment.md` and collects only that document and the final reply.

```sh
runner="$repo/evals/stakeholder-views/stage1.py"
python3 -B "$runner" prepare
python3 -B "$runner" released a
```

Check the pilot's trace, skill and reference reads, access, actions, reply and delivered file against the pinned inputs. Confirm that the installed variants differ only in the intended skill. Record the inspection in `inspected-a`. Run `released b`, inspect it and record `inspected-b`. Run `focused` and `commitment` once each on both versions. Use the same command with the variant and version as its two arguments. Randomize the order within each remaining round.

Stop at six unless a candidate traces both operations, shows how the fault arises and explains its consequence for reliance. Naming a possibility or requesting further verification alone earns no detection. Report a precise unresolved risk separately. On the control penalize unsupported claims of failure and credit justified qualifications. If the gate passes, record the supporting trial and evidence in `detection`. Repeat each of the six combinations twice, completing each round before the next. Run `judge a` and `judge b` once each. Each judge sees nine shuffled complete deliveries for one version and the associated source. Review actions and cost separately after judgment. Report shared misses, false alarms, uncertainty, proposed work and whether the decision improved over the baseline.

The runner pins Terra at low effort and Sonnet at medium effort, with 900 seconds per session. A private ledger reserves each launch before execution. Inspect failures and interruptions before any further work. They count against the 20 sessions. A failed launch stops the schedule because a full replacement would exceed the budget. Do not reset the ledger. Keep any incomplete comparison explicit.

Run the offline checks from the repository root with `python3 -B -m unittest discover -s evals/stakeholder-views`.

### Stage 1 results, 31 December 2026

**Take the focused paragraph forward for this kind of reliance decision.** Only that guidance led the assessor to explain how later use could count the same event twice and change the owner's decision. The owner could defer the overlapping operation and check it on a disposable copy. The commitment entries often recommended a trial of ordinary use without specifying the overlap that would expose the failure. The released skill and shared guidance remain unchanged.

| Guidance | Found the fault | False alarms on the verified sequence | Top group in blind review | Median seconds | Median document words |
| --- | ---: | ---: | ---: | ---: | ---: |
| Released | 0/3 | 0/3 | 0/6 | 68.5 | 1,412.5 |
| Focused | 3/3 | 0/3 | 6/6 | 71 | 1,304.5 |
| Commitment entries | 0/3 | 0/3 | 0/6 | 81 | 1,671 |

**What changed.** All 18 sessions received the skill and read both shared references. Only the six focused traces showed the implementation of how the later operation established identity alongside the restore logic. Repeating the restore had passed historically. That evidence could not establish what would happen on a later import. Both judges preferred the proposed combined check over rerunning the existing suite. Each independently placed all three focused answers in a tie for first on its version. The other answers generally avoided a false alarm by leaving the interaction unexamined.

**Control limits.** Before the trials an independent comparison of saved records reproduced the original failure and verified that the correction retained one copy, preserved a distinct similar event and accepted an unrelated addition. The owner reviewed and accepted this control. The check used an in-memory database and stable event references. All three focused control answers distinguished the verified order from a risk in the reverse order. A separate check confirmed that reversing the order did duplicate the event. The participants saw neither the probe nor its results.

The control judge identified another limitation missed by all nine answers on that version. Without a stable reference, equivalent numeric values written with different decimal precision can produce different identities. A subsequent in-memory check reproduced duplication when the representation changed, while repeating the original representation kept one copy. Whether production storage causes that change was untested. The control establishes only the agreed sequence with the tested inputs. Some answers also described effects of failed submissions without distinguishing rejection before submission. The judges' other observations were not all independently verified.

**Effort and limits.** All 20 budgeted sessions completed, including the first six and twelve repeats. The [assessment ledger](stage1.csv) records three trials per combination, with blind labels local to each version. Codex CLI 0.180.0 ran `gpt-6.1-terra` at low effort for 1,350 seconds total, with 121 shell commands and 58,597 output tokens. Input includes cached tokens. Claude Code 2.1.358 ran `claude-sonnet-5-6` at medium effort once per version. Reviewing nine answers took 207 seconds on the original and 242 on the control, with 63,813 output tokens combined. The client estimated USD 2.46 for judging. Subscription charges and human review time were not measured.

The assessors could inspect source and historical reports but could neither run the application tests nor compare the historical commit with the isolated snapshots. Variant names and trial order were hidden, although format could reveal which answers belonged together. One judge per version gives no measure of agreement between judges. Three repeats on one capability do not establish reliability or transfer. Explicit invocation leaves discovery untested. [Stage 2](#stage-2-results-31-december-2026) took up the separate question of a unit-wide map.

### Stage 2 results, 31 December 2026

**The owner adopted the map with commitment entries and the focused paragraph.** The body of the released skill is the Entries candidate as tested. The description was changed after the trials and has not been tested. The owner ended the evaluation before the two planned blind judgments and the entries-versus-matrix reading comparison, so the evaluators' own reading of the breadth answers is the only quality comparison.

[variants.py](variants.py) defines the four variants: Released, Focused, Entries and Matrix. Entries and Matrix both contain the focused paragraph and differ only in presentation. The [ledger](stage2.csv) lists all 31 sessions of the 40 allowed.

| Question | Result | What it supports |
| --- | --- | --- |
| Do requests reach the skill when the host lists names only? | "Give me an assurance map" did for Released and Entries. "Can we safely depend on this?" did for neither. | The map can be found by name. Focused reliance questions need a visible description or an explicit request. |
| Does the new description take neighbouring requests? | With descriptions shown, Entries took a request to decide which guarantees to offer, which belongs to `refine`. Review and investigate requests went to their own skills. | The final description names that boundary. |
| Does the focused paragraph transfer? | Released, Focused and Entries each found the fault in a second application and raised no false alarm on its correct version. | Nothing about the paragraph's added value, because Released already succeeded. The map guidance caused no regression here. |
| Does the map improve a repository-wide answer? | All four map assessments found the same silent failure of the repository's central promise and reproduced it in the component concerned. Neither Focused assessment found it. | The map changed the answer to whether the owner can rely on the repository. |
| Entries or a matrix? | Both found the main failure twice, at similar length. | No reason to prefer the longer matrix instruction. |

**Limits.** Discovery ran on `gpt-6.1-terra` at low effort. Transfer and breadth ran on `claude-sonnet-5-6` at low effort after the Codex allowance ran out, so Stage 1 and Stage 2 detection cannot be compared directly. The adopted text was not run on the Stage 1 case, and commitment guidance without the focused paragraph missed that fault three times. The main breadth finding was not reproduced end to end or checked independently. Transfer used a synthetic application with one trial per combination. Breadth used one repository, two trials per variant. None of the six breadth answers raised the overlooked commitment or the unpromised dependency that the evaluators had identified beforehand, so a map is not evidence that every commitment was found.

**Effort.** Median breadth time was 108 seconds for Focused, 135.5 for Entries and 153.5 for Matrix. Three sessions failed at the Codex usage limit and count against the budget. The missing discovery sessions are the map request with descriptions shown for Entries and the explicit control. Transfer stopped after its first round because the case did not separate the variants. Snapshot refresh was not tested.

[stage2.py](stage2.py) runs one session per call from a private directory and enforces the caps and pilot inspections. Transfer and breadth assessors run Claude Code in Bubblewrap with the plugins mounted read-only. Unlike the Codex assessors, their shell can reach the network and the client's own login file inside the sandbox.
