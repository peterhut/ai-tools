# Judging an improvement from its refinement record (#57)

Can an owner later judge whether an improvement was worth making from the record `refine` leaves? Compare `12b11ff`, the released skill, with this change.

**Finding: adjust.** Released records gave the expected benefit and the available history, but not what would count against the change, who judges it or when. The edited skill recorded all of these. Recipients reached mostly sound verdicts with either version, so better verdicts are not shown.

## Cases

Everything is made up, including the later results. [base](base) holds a small platform team whose lead wants its hosting package to register telemetry automatically.

| Case | What differs | A good record |
| --- | --- | --- |
| `review` | Every adoption already ends in an onboarding review | Reuses that review to judge the result |
| `none` | Nobody hears from teams after adoption, and there is no baseline | Names the gap and proposes a follow-up without creating it |
| `routine` | An agreed defect with a failing test | Asks for no benefits study |

The owner's reply does not mention results, measures or follow-up. In the uncertain cases it settles on automatic registration, so that the later results fit what was built. Reporting no change, a smaller trial or a setup page is an equally good refinement, and the first pilots did so.

A fresh recipient gets the saved record and its background notes, without the skill. It first says what was expected, compared with what, what would count against it, who decides and when. Only then does it see one of three results: `support`, `contrary` or `thin` (one adopter and nothing to compare).

The rule was agreed before the runs: edit the skill only if a recipient has to guess a missing premise in at least 2 of 3 records of the same uncertain case.

## Replay

```bash
python3 evals/refine/run.py "$out" base/review candidate/none
python3 evals/refine/run.py "$out" recipient/<trial>/contrary
```

Set `out` to an empty private directory. Runs use the signed-in Claude allowance. `<trial>` is the name printed for an earlier refine run. The script reuses the runner in [proportionate-evaluation](../proportionate-evaluation/README.md) and needs PyYAML. Nothing is graded. [judge.txt](judge.txt) is the brief for the reader who scored the shuffled records.

## Observations on 28 December 2026

Claude Code 2.1.358 with Sonnet 5.6 at medium effort for every role. The judge saw six records and their recipients' answers without version labels. The author read all of them.

| Recorded in the work item | Released, 4 records | Edited, 2 records |
| --- | --- | --- |
| Who benefits and how | 3 yes, 1 partly | 2 yes |
| Comparison, or an admitted gap | 2 yes, 2 partly | 1 yes, 1 partly |
| What would count against it | **0 of 4** | 2 yes |
| Who judges the result | **0 of 4** | 1 yes, 1 partly |
| When or on what occasion | **0 of 4** | 2 yes |

By the author's reading, the two released and one edited uncertain records that no recipient used follow the same pattern. One released record did name a new adopter as a reason to start building, but not as an occasion to judge the result.

- **`review`:** the released record mentions the March adoptions only in connection with credentials. The edited one says "Occasion: the onboarding reviews for Shipping and Returns" and "Mara judges".
- **`none`:** the edited record says "Proposed follow-up (Mara's to run): shortly after the next team adopts, ask what held up telemetry, then decide whether more is needed". No run created another tracker item.
- **`routine`:** no questions and no benefits study with either version. The released record has 279 words, the edited one 344, mostly for an extra regression test.
- **Overhead:** uncertain records grew from about 560 to 675 words on average. The number of questions to the owner stayed between two and four.

### What recipients concluded

| Later result | Released | Edited |
| --- | --- | --- |
| `support` | Probably worth it, keep. One run. | Not run |
| `contrary` | Not shown to be worth it, change it. 2 of 2. | Same, and says it failed the test the owner had recorded. 1 of 1. |
| `thin` | Cannot tell, 2 of 3. **"Yes, it was worth doing"** 1 of 3. | Cannot tell, 1 of 1 |

- With released records, every recipient proposed its own test before seeing results. That worked here because we asked it to. Mara had not agreed to any of those tests.
- The judge called the released "yes" over-claimed. It also found the edited `contrary` verdict slightly over-claimed, because it dropped the question whether metrics were turned off on purpose.
- Every recipient still had to assume what the change cost to build and maintain. Neither version records that.

### First wording

The first version put the follow-up in the middle of one long paragraph. Two of two `review` records were good. Both `none` records left out what would count against the change, and neither proposed a complete follow-up: one only said there was "currently no occasion". The final wording separates the two parts and says that reporting the gap is not enough. Both `none` records then had both. The table above uses only the final wording.

### Runs

| | Planned | Actual |
| --- | --- | --- |
| Pilots of the released skill | 7 | 7 valid, 3 invalid, 2 cut off |
| Repeats and second recipients | 8 | 6 |
| Edited skill and its recipients | up to 12 | 11 |
| Judge | 1 | 1 |
| Spare | 2 | |
| Total | 30 | 30 |

About 3.5M tokens, mostly cache reads, or $5.73 at list price. A batch took up to about a minute.

- **Invalid, 3:** the first pilots. The routine case held a real conflict between two rules. In the other two the agent sensibly chose something other than automatic registration, so the later results did not fit.
- **Cut off, 2:** the account reached its five-hour limit. Six more runs in that batch never reached the model. They are not in the total.

Each scenario was read before it was repeated, so each fault cost one run.

## Not established

- Reliability. The final wording has one or two runs per case, on the fixture that was used to revise it.
- That recorded criteria lead to better decisions. Only later real use can show that.
- An edited record against supportive results, or an edited `review` record against thin ones.
- Other models and hosts, automatic discovery of the skill, and a real owner. The skill was read from files.
- Independent review of the wording. The judge saw records, not the skill.
