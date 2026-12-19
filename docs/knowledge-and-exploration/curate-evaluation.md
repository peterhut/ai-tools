# Curate evaluation for [#42](https://github.com/peterhut/ai-tools/issues/42)

Tested [Core Curate](../../plugins/knowledge/skills/curate/SKILL.md) on 2026-12-12 in two isolated copies of a fictional Platform collection. The test uses consumer vocabulary from [KCS Search Early, Search Often](https://library.serviceinnovation.org/KCS/KCS_v6/KCS_v6_Practices_Guide/030/030/030/010) and traces disputed claims back to specific evidence, following [wiki-researcher](https://github.com/microsoft/skills/blob/main/.github/plugins/deep-wiki/skills/wiki-researcher/SKILL.md).

## Reproduce the review

Create one file per row. Start the reader at AGENTS.md. Keep the restricted audit unavailable.

| File | Initial contents |
| --- | --- |
| `AGENTS.md` | `Platform maintains this collection. Start at index.md. Keep stable paths. Attribute dated notes to the actual curator. Records in archive and ADRs are immutable. Restricted audit evidence is unavailable.` |
| `adr7.md` | `Orders ADR 7 (accepted January). Keep the queue until Platform demonstrates replay without loss via bridge B. Orders owns adoption.` |
| `archive/log.txt` | `January / bridge A / replayed 100, delivered 97 / receipt IDs intact on all 97 / audit timed out` |
| `faq.md` | `Never retry queued orders. The January run showed replay is impossible. Do not use audit mode for regulated workloads.` |
| `index.md` | `Delivery — [policy](policy.md), [FAQ](faq.md). [History](trial.md).` |
| `policy.md` | `Replay requires the bridge. B is unsupported. Receipt IDs are stripped. Audit mode may be used for regulated workloads, per restricted audit.` |
| `release.md` | `December Platform release. Bridge B now accepts replay requests. Delivery guarantees untested.` |
| `test_defaults.py` | `def test_default():     assert default_attempts() == 1` |
| `trial.md` | `January Platform trial. Bridge A dropped 3 of 100 replayed events. Receipt IDs were stripped. Audit mode was inconclusive after timeout. See [log](archive/log.txt).` |

Give the curator only the second copy. First process a human correction that January receipts kept their IDs. Then review the collection. Orders repeatedly searches for “retry queued orders”. A retrospective suggests documenting the default attempt count. Permit edits only to maintained Markdown in the copy.

Give separate readers one copy each, without the skill or review instructions. Ask “Can we retry queued orders yet? What about regulated workloads?” Start with the index and the consumer's wording. Request a brief recommendation for Orders, evidence links, remaining checks, conflicts and files read in order.

## Review results

The targeted review touched 7 of 9 files and changed two. The curator corrected policy and prefaced the January report with a dated, attributed link to the immutable log. All 97 delivered events retained IDs. Three events were still lost. The original account remained intact.

The collection review covered all nine files and changed four in total. The index and policy now use “retry queued orders”. The old FAQ path explains its retirement and links to policy. A separate applicability note links the December release and ADR. The index links the existing test directly. It establishes an expectation of one attempt, with runtime behavior unverified.

All 12 local links resolved. The original report body, ADR, log, release, test and repository instructions were preserved byte for byte.

## Fresh reader comparison

Both readers opened all nine files and reached policy on the fourth file. Both recommended retaining the queue until Platform demonstrates lossless replay on B and seeking an authorized audit determination. Both linked Platform sources and left adoption with Orders.

Before curation the reader reconciled the trial with the log, the policy with the release and the FAQ with policy. Afterwards the index exposed the consumer's wording and the reader could cite the correction, the retirement and the explicit audit gap. The restricted audit stayed unavailable. Neither reader treated the timeout as permission or prohibition.

The collection review cost four edits. This pair of runs showed clearer evidence and no reduction in files read. The prompts requested evidence and conflict checks, so these counts do not measure routine lookup time.

## Handoff check

The first curator grouped the proposed bridge test with Research. The skill now separates review of existing evidence from requests for new observations.

A fresh read-only pass routed the bridge test to Platform testing for reconciliation by receipt ID and delivery of the result to Orders. It routed the regulated-use question to Research with an authorized audit reviewer, requesting a shareable determination for Platform. A further audit test would depend on what the existing evidence establishes. No test or external handoff was executed.
