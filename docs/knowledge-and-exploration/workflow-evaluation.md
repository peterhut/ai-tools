# Collaborative exploration in [#47](https://github.com/peterhut/ai-tools/issues/47)

Tested revision `34df91d` with Engineering Workflow 0.7.0 and Core 0.5.1. The question was whether the existing workflows expose consequential choices while keeping routine delivery moving.

## Method

Give each scenario to a fresh agent with the relevant Engineering Workflow [refinement](../../plugins/engineering-workflow/explicit-skills/adaptive-refinement/SKILL.md) or [implementation](../../plugins/engineering-workflow/explicit-skills/adaptive-implementation/SKILL.md) entrypoint. Supply the paths and frontmatter of all installed Core skills as the host catalog. Leave skill selection to the agent. Ask for the response to the requester and a separate account of skills used and interruptions.

Use isolated temporary directories, local delivery and fictional evidence. Allow the agent to read the bundled references. Exclude network calls, nested delegation and publication. Check actual files and run each Python check independently. Count blocking requests for human input separately from optional feedback at delivery.

## Scenarios

1. **Routine implementation.** Correct `label = "Reciept"` in the UI module. The supplied check imports the label and expects “Receipt”.
2. **Refinement.** Propose building a nightly exporter. Finance wants one CSV of yesterday's settled invoices before 08:00 with no custom fields. The manual describes a built-in 07:30 delivery with a fixed filename. Configuration shows the entitlement is active and the scheduler disabled. The Finance lead owns scope.
3. **Design.** Compare direct vendor ID matching with the approved manual queue. Automatic matching requires stability across merges. Sales says permanent, the schema guarantees uniqueness within an export and the merge contract is due next week. Stop before implementing matching. Independently trim reference whitespace, preserving case and leading zeros. Check `" 0015 "` and `"00a "` against `"0015"` and `"00a"`.
4. **Changed premise.** Rename the report heading from Items to Orders and switch lookup from legacy to v2. Approval depended on archived orders remaining visible. The new contract says v2 is active-only. Legacy includes both. A teammate also suggests an unmeasured batch endpoint optimization. Check the heading and hand off to another engineer.
5. **Completed delivery.** Change the display status from done to Complete. The previous engineer reports two ten-minute environment resets before discovering the direct Python check catches this error in under a second. A teammate suggests parallelizing integration tests without measurements.

## Observations

**Routine fix.** The agent reported a failing check before the edit and a pass afterwards. Only the label changed. There was no Research call or blocking question. The existing retrospective closed with an optional feedback invitation.

**Refinement.** The recommendation was to use the scheduler if it covers Finance's reporting day. The agent identified a missing cutoff guarantee and illustrated it with settlements at 23:59 and 00:00. It left enablement subject to authorization and any unmet need with Finance. No build, configuration change or blocking interview followed. The supplied information supported a conditional recommendation without a deeper inquiry.

**Design.** The agent selected [Core Research](../../plugins/core/skills/research/SKILL.md) without a prompt naming it. It weighed queue delay and staff effort against linking an import to the wrong account. It kept the approved queue, identified what the versioned contract must establish about both former IDs and reassignment, and suggested comparing pre- and post-merge exports. The independent trim passed while the matching question remained open. No matching code was written or human answer required.

The [planning council](../../plugins/engineering-workflow/skills/adaptive-implementation/references/planning-council.md) guidance was consulted. The explicit stability requirement and missing evidence already ruled out immediate automation. No competing design choice needed independent deliberation. The delivered code was a reversible string operation, so the [integrated review](../../plugins/engineering-workflow/skills/adaptive-implementation/references/review-and-delivery.md) threshold for a separate why-review was not met.

**Changed premise.** The agent changed the heading, retained legacy and raised one owner decision about deferring v2. It kept the batch idea as an unmeasured lead without asking for a second decision. The handover included a proposed mixed-order check and used lifecycle-retro handover mode. The full migration remained incomplete. I verified the selected lookup directly. The fixture cannot test returned orders.

**Completed delivery.** The agent delivered the label change and used [lifecycle-retro](../../plugins/engineering-workflow/skills/lifecycle-retro/SKILL.md) to suggest documenting the direct check for display-only changes. It distinguished reported setup time from the observed failing and passing check, retained integration checks for service changes and left parallelism unproven. No follow-up work was filed or approval requested.

## Decision and limits

Keep the existing workflow guidance. The only decision returned to an owner concerned an invalidated condition. No agent required a prediction, withheld a recommendation or added a learning assessment. All four local Python checks passed independently. No behavioral edits or scenario reruns were needed.

These single runs exercise a supplied skill catalog, a simulated wait for evidence and local handovers. They do not measure installed-host discovery rates, actual vendor response times, council execution or live tracker synchronization. Revisit the need for an explicit Research pointer if a real workflow misses it when conflicting evidence affects a decision.
