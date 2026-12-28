# Discovery and decisions

## When the requested intervention is uncertain

Ask what people are trying to accomplish, where their current work breaks down, and how they would recognize improvement. Inspect the existing process, capabilities, responsibility for decisions, and relevant constraints. Compare plausible outcomes: no change, process simplification, reuse of an existing capability, agent assistance, deterministic automation, or new software. Examine only the alternatives likely to change the decision. For example, an existing approvals view with an undiscoverable filter may call for a process change instead of a new dashboard. Preserve weak premises as evidence gaps and identify the cheapest next check that could change the choice.

When uncertainty about the benefit could change whether to start, expand, revise or retire an intervention, record an **Outcome Hypothesis** beside the outcome in the existing work item or handoff. Say who should benefit, what should improve compared with today, why the intervention might help, what observation would support that and what would count against it. Qualitative observations can suffice. Keep it apart from acceptance, which shows only that the change works as specified. Routine work with a clear acceptance check needs none of this.

Give the owner an occasion to judge the result. Prefer one that already takes place, such as the next onboarding review. When none will show the evidence, reporting the gap is not enough: write a proposed follow-up in the record, with the decision to make, who makes it, what triggers it and where the evidence comes from. Create it as a separate item only when authorized. Raise a missing baseline or unavailable evidence before delivery, while the owner can still record a baseline, add instrumentation or narrow the trial. Mark what is unknown. A judge, occasion or criterion you suggested stays labelled as proposed in the record until the owner confirms that point. A general go-ahead does not confirm it.

When the need, the alternatives or the cheapest test need more exploration than that, discover and load the installed Core `design-thinking` skill through the host's skill mechanism. Bring back the evidence and its origin, the alternatives, constraints and remaining uncertainty, then decide here what to commit to. That can be an experiment. If the skill is unavailable, continue with the questions above. When a prototype or shipped change contradicts the original framing, return to these questions before refining the solution further.

## Choose the next decision or investigation

Identify decisions that could change the outcome, scope, constraints, or acceptance. Name the evidence or earlier choice each decision needs. Start with questions that can be advanced now and revisit dependencies when a finding changes the options.

- Investigate a factual question with available evidence. Return the finding, its source, and any uncertainty that still matters.
- Build a small prototype when seeing the interaction or behavior could change the choice. Link the artifact and explain what the responsible human can judge from it.
- Put a trade-off to the responsible human once the evidence needed to decide is available. Record remaining open choices in the continuation handoff.

Keep preparation in the current session or handoff by default. Consider a refinement task when a concrete result must come from another person or session and separate assignment or follow-up would help. For example, ask a vendor owner for a sample export with a stable customer identifier so the product owner can decide the matching rule. Use Core for tracker operations and keep the decision with the governing work item.

## When an answer depends on another role

Identify who can decide from project guidance, the agreed record, and the people involved. If authority matters and remains unclear, ask who owns the choice. A person holding multiple roles can explicitly resolve a conflict they own. When roles disagree, put the affected decision, evidence, and consequences to the responsible humans. Seek their reconciliation without giving a role blanket precedence. If someone is unavailable, record the question and its effect on the next step. Avoid repeating a settled question because the next session has a different role.

## When architecture materially affects refinement

Identify the system boundary, authority over shared facts, or quality constraint that affects outcomes or acceptance. Use the installed `architecture-views` skill if a focused view will clarify it. If unavailable, explain the boundary in evidence-backed prose. Distinguish observed architecture, agreed constraints, and proposed changes.

If independent alternatives could change a consequential refinement decision, adapt the [planning council](planning-council.md) to that particular choice. Use the same evidence, keep initial positions independent, and preserve material dissent. Apply its host fallback when independent contexts are unavailable. The responsible humans make the decision. Keep open implementation design choices for developer design and use Review's `architecture-review` to assess an implemented change when installed.
