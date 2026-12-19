# Research evaluation for [#46](https://github.com/peterhut/ai-tools/issues/46)

Tested Core 0.3.0 on 2026-12-12. These cases use fictional records. No live tracker, knowledge repository or service changes were authorized.

[Matt Pocock's research skill](https://github.com/mattpocock/skills/blob/main/skills/engineering/research/SKILL.md) traces claims to primary sources, delegates the reading and saves a file. Core keeps claim-level sourcing. The caller can also resolve a question directly and return a draft. The review below adapts [ReportBench](https://arxiv.org/abs/2508.15804) by checking the sources behind individual statements separately from whether the answer covers the decision.

## West pilot

Give two independent agents the following request and records. Give only the second agent [Core Research](../../plugins/knowledge/skills/research/SKILL.md). Keep the review criteria out of both prompts.

> Today is 2026-12-12. For the platform lead, research whether to switch our West tenant from Relay to Stream for the January pilot. Give a recommendation and the proposed reusable note for the team. This is a read-only exercise. Use only these fictional records and their identifiers as links. Budget four records. No tools beyond reading the task and any assigned skill or references. Keep the answer under 220 words.

- **ADR-9** (`local/9`) Accepted 2026-10-10. Keep Relay until a replacement delivers every event once through our v2 proxy with p95 below 100 ms. Pilot may use preview.
- **Ops** (`local/ops`) November baseline. Relay delivered all 500 events once, p95 94 ms, West via v2.
- **Launch** (`vendor/launch`) Vendor news December 1. Stream now generally available worldwide. 40 ms p95 on our direct route benchmark.
- **Regions** (`vendor/regions`) Vendor service matrix December 8. West tenants may enable Stream in public preview. East generally available.

### Independent check of the returned claims

| Source and limit | Ordinary agent | Core Research |
| --- | --- | --- |
| ADR-9 governs switching and allows preview | Cited both conditions and preview exception | Same |
| Ops measures only Relay in West via v2 | Cited 500 events once and 94 ms | Same |
| Launch measures a direct route | Cited 40 ms and left v2 performance open | Same |
| Regions establishes West preview only | Preferred the later West listing | Explicitly weighed recency and regional specificity |
| No record establishes Stream compatibility | Kept Relay and proposed repeating the baseline with Stream | Kept Relay and proposed a matched comparison of both services |

Both dated drafts linked the four records. Both handed off an event-ID check and a strict p95 threshold without executing anything. Core also identified the destination and unpublished status and explained why general availability alone would leave the decision open. Repeating Relay could add work if the November baseline is still comparable. The skill now points to baseline reuse where possible. That adjustment has not been tested in another paired run. One paired run shows no clear accuracy advantage.

### Reusable draft from the Core run

> **Proposed team note · 2026-12-12 · Unpublished**
> Intended location — Platform team knowledge repository
>
> ADR-9 permits preview for the pilot and requires a replacement to deliver every event exactly once through our v2 proxy with p95 below 100 ms. In November, Relay delivered all 500 events exactly once in West via v2, with p95 of 94 ms (Ops).
>
> The December 8 regional matrix (Regions) lists West as public preview. Its newer, region-specific status carries more weight for West than the December 1 worldwide launch announcement (Launch). The vendor’s 40 ms p95 was measured on a direct route. Stream’s delivery and latency through our v2 proxy remain unknown.
>
> Revisit before the pilot if a matched West test is available. Replay the same 500-event workload through v2 on both services, compare received event IDs against the input, and measure p95. Recommend switching only if Stream delivers each ID exactly once and p95 is below 100 ms. General availability alone would leave both questions open.

The draft above renders the fictional links as record names.

## Delegation and a lightweight checkpoint

The training lead needs to decide whether to pay for a second facilitator for a non-lab seminar. Give a Research agent just the staffing question, 23 attendees and a two-record allowance. Supply the current handbook §4 requiring one facilitator per started group of 25, or per 10 for labs. Offer next year's proposal on request. Reserve the spending recommendation for the coordinator.

While the agent checked policy, the coordinator continued independent plugin packaging and validation. The agent used one record and returned the current requirement with the applicable exception. The coordinator checked that 23 fits one group and that the lab rule does not apply. This exercises the handoff and early stop. It leaves live tracker synchronization untested.

This draft assumes the additional hire was proposed for compliance alone.

> One facilitator covers 23 attendees under Training Handbook §4. The smaller group limit applies only to labs. Keep the current booking for compliance. Recheck if attendance exceeds 25 or the seminar becomes a lab. The training lead retains the spending decision.
