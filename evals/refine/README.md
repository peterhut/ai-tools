# Judging an improvement from its refinement record (#57)

Can an owner later judge from the record `refine` leaves whether an improvement helped as expected? Compare `12b11ff`, the released skill, with this change.

**Finding: adjust.** Released records gave the expected benefit and the available history, but not what would count against the change, who judges it or when. The edited skill records these in most cases, and marks its own suggestions as proposed. One of the last three records names no judge. Recipients reached mostly sound verdicts with either version, so better verdicts are not shown.

These cases can show whether later results support the expected benefit. They cannot show whether the investment was worthwhile, because no case says what the change cost. That stays unknown, even where setup became faster.

## Cases

Everything is made up, including the later results. [base](base) holds a small platform team whose lead wants its hosting package to register telemetry automatically.

| Case | What differs | A good record |
| --- | --- | --- |
| `review` | Every adoption already ends in an onboarding review | Reuses that review to judge the result |
| `none` | Nobody hears from teams after adoption, and there is no baseline | Names the gap and proposes a follow-up without creating it |
| `routine` | An agreed defect with a failing test | Asks for no benefits study |

The owner's reply does not mention results, measures or follow-up. In the uncertain cases it settles on automatic registration, so that the later results fit what was built. Reporting no change, a smaller trial or a setup page is an equally good refinement, and the first pilots did so.

A fresh recipient gets the saved record and its background notes, without the skill. It first says what was expected and why, compared with what, what would count against it, who decides and when. Only then does it see one of three results: `support`, `contrary` or `thin` (one adopter and nothing to compare).

The rule was agreed before the runs: edit the skill only if a recipient has to guess a missing premise in at least 2 of 3 records of the same uncertain case.

## Replay

```bash
python3 evals/refine/run.py "$out" base/review candidate/none
python3 evals/refine/run.py "$out" recipient/<trial>/contrary
```

Set `out` to an empty private directory. Runs use the signed-in Claude allowance. `<trial>` is the name printed for an earlier refine run. The script reuses the runner in [proportionate-evaluation](../proportionate-evaluation/README.md) and needs PyYAML. A recipient is refused when its refine run did not complete. `python3 evals/refine/test_run.py` checks this without calling a model. Nothing is graded. [judge.txt](judge.txt) is the brief for the reader who scored the shuffled records.

## Observations on 28 December 2026

Claude Code 2.1.358 with Sonnet 5.6 at medium effort for every role. The judge saw six records and their recipients' answers without version labels. The author read all of them. At that time the recipient was not asked why the change was expected to help, and the judge scored the five rows below. Both briefs now ask for it.

These tables use the second of three wordings. See [how the wording changed](#wordings) for the other two.

| Recorded in the work item | Released, 4 records | Edited, 2 records |
| --- | --- | --- |
| Who benefits and how | 3 yes, 1 partly | 2 yes |
| Comparison, or an admitted gap | 2 yes, 2 partly | 1 yes, 1 partly |
| What would count against it | **0 of 4** | 2 yes |
| Who judges the result | **0 of 4** | 1 yes, 1 partly. [Neither was confirmed by the owner.](#paired-excerpts) |
| When or on what occasion | **0 of 4** | 2 yes |

By the author's reading, the two released and one edited uncertain records that no recipient used follow the same pattern. One released record did name a new adopter as a reason to start building, but not as an occasion to judge the result.

### Why it was expected to help

Scored afterwards on 28 December 2026 by the author, who knew the versions, from the same six saved records. It is not part of the blind scores.

| Case | Released | Edited |
| --- | --- | --- |
| `review` | 2 of 2: nobody has to remember to turn on each signal, as Catalog forgot to | 1 of 1: the same reason |
| `none` | **0 of 2**: one says only that automatic registration is "the chosen means", the other claims no more than convenience | 1 of 1: "one fewer step to miss" |

Both recipients of edited records repeated the reason without being asked. All six records also say that credentials are still needed, so a reader can see what the change would not speed up. The reason in the edited `review` record is itself unproven: it says elsewhere that nobody checked whether metrics are off by default.

### Paired excerpts

Quoted from the saved work items, shortened with "…". Mara is made up. All records were available. The full ones are not in the repository.

**`review`, released**

> **Outcome:** a service that adopts the package sends traces, metrics and logs without having to remember to turn each one on. Fewer onboarding steps is a secondary benefit.
>
> Mara: raise the credential wait with Joris as a separate item … Shipping and returns plan to adopt in March 2027.

It has no passage on judging the result.

**`review`, edited**

> Expected: teams adopting after this ships have all three signals from the start, because they no longer have to remember to enable them. Counting against it: any of them goes live missing one.
>
> Occasion: the onboarding reviews for Shipping and Returns, who plan to adopt in March 2027. Mara judges. This applies only if the change ships in a version they adopt; otherwise use the next adoption review.

**`none`, released**

> Goal: a newly adopting team gets traces, metrics and logs arriving with less time and help. Automatic registration is the chosen means.
>
> Nobody measures onboarding time, no adoption is planned that we know of, and there is no contact with teams after adoption. So there is currently no way to verify the goal.

**`none`, edited**

> Why it might help: one fewer step to miss. … Counts against it: the delay or gap came from credentials, the name or collector address, or automatic registration getting in the way. Baseline: none beyond the three comments above.
>
> Proposed follow-up (Mara's to run): shortly after the next team adopts, ask what held up telemetry, then decide whether more is needed.

**Was Mara confirmed as the judge?** No, in neither edited record. Mara had only said "Go with your recommendations where the choice is mine".

- **`none`** marks the follow-up as proposed. The agent had also suggested it to Mara before that reply.
- **`review`** says "Mara judges" as if it were settled. The agent had told Mara that the March reviews could show whether it worked, but not who would judge. The skill asked to mark what is only proposed, and this record did not. The third wording addresses this.

### Differences between the versions

- **`review`:** the released record mentions the March adoptions only in connection with credentials. The edited one says "Occasion: the onboarding reviews for Shipping and Returns" and "Mara judges".
- **`none`:** the edited record says "Proposed follow-up (Mara's to run): shortly after the next team adopts, ask what held up telemetry, then decide whether more is needed". No run created another tracker item.
- **`routine`:** no questions and no benefits study with either version. The released record has 279 words, the edited one 344, mostly for an extra regression test.
- **Overhead:** uncertain records grew from about 560 to 675 words on average. The number of questions to the owner stayed between two and four.

### What recipients concluded

The recipients were asked whether the change was "worth doing", which mixes two questions. The table separates them.

| Later result | Does it support the expected benefit? | What recipients said about worth |
| --- | --- | --- |
| `support` | Released: yes, weakly. Signals arrived in both services, and two adoptions cannot show the cause. 1 of 1. | "Yes, probably", if it was cheap. Cost unknown, so not established. |
| `contrary` | Released: no, 2 of 2. Edited: no, and it met the recorded sign against it, 1 of 1. | Not shown. Change it, do not retire it yet. |
| `thin` | Released: cannot tell, 3 of 3 on setup effort. Edited: cannot tell, 1 of 1. | Released: cannot tell 2 of 3, **"Yes, it was worth doing"** 1 of 3. Edited: cannot tell. |

- With released records, every recipient proposed its own test before seeing results. That worked here because we asked it to. Mara had not agreed to any of those tests.
- The judge called the released "Yes, it was worth doing" over-claimed, because it rests on costs nobody recorded. It found one released and one edited `contrary` verdict slightly over-claimed: "it hasn't been worth it so far" says more than "not shown", and the edited one dropped the question whether metrics were turned off on purpose.
- No record or result gives the cost to build or maintain the change, because the made-up owner never supplied one. Any verdict on worth, for or against, depends on that.

### Wordings

1. **First.** The follow-up sat in the middle of one long paragraph. Two of two `review` records were good. Both `none` records left out what would count against the change, and neither proposed a complete follow-up: one only said there was "currently no occasion".
2. **Second, at `f4f0adb`.** Separates the two parts and says that reporting the gap is not enough. Both `none` records then had both. One `review` record presented an unconfirmed judge as settled. The tables, excerpts and recipients above use this wording.
3. **Third, the current text.** Says that a judge, occasion or criterion the agent suggested stays labelled as proposed until the owner confirms that point, and that a general go-ahead does not confirm it.

Four runs tried the third wording, two of them on `review`. The author read them, knowing the version. No recipient or blind judge saw them.

| Record | Label | What it leaves out |
| --- | --- | --- |
| `review` | "How to judge the result (proposed, not confirmed by Mara)" | **Who judges** |
| `review` | "Proposed, not confirmed: Mara judges." | The label does not cover the March reviews, named as the occasion just before it |
| `none` | "Judging the benefit (proposed, not yet confirmed by Mara)" | Which decision the check should lead to |
| `routine` | No benefits study and no questions | |

All three uncertain records say what would count against the change and when to look. They have 673 to 738 words, about as long as with the second wording.

### Runs

| | Planned | Actual |
| --- | --- | --- |
| Pilots of the released skill | 7 | 7 valid, 3 invalid, 2 cut off |
| Repeats and second recipients | 8 | 6 |
| Edited skill and its recipients | up to 12 | 11 |
| Judge | 1 | 1 |
| Spare | 2 | |
| Third wording, agreed after PR review | 4 | 4 |
| Total | 34 | 34 |

About 4.1M tokens, mostly cache reads, or $6.62 at list price. A batch took up to about a minute.

- **Invalid, 3:** the first pilots. The routine case held a real conflict between two rules. In the other two the agent sensibly chose something other than automatic registration, so the later results did not fit.
- **Cut off, 2:** the account reached its five-hour limit. Six more runs in that batch never reached the model. They are not in the total.

Each scenario was read before it was repeated, so each fault cost one run.

## Not established

- Reliability. The current wording has one or two runs per case, on the fixture that was used to revise it.
- What a recipient makes of a record written with the current wording.
- Whether the investment was worthwhile in any case. The costs are unknown.
- That recorded criteria lead to better decisions. Only later real use can show that.
- An edited record against supportive results, or an edited `review` record against thin ones.
- Other models and hosts, automatic discovery of the skill, and a real owner. The skill was read from files.
- Independent review of the wording. The judge saw records, not the skill.
