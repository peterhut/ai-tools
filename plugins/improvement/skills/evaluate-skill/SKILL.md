---
name: evaluate-skill
description: Design or run evaluations and interpret saved evidence when creating, materially changing, simplifying or considering retiring an agent skill. Check discovery, usefulness and regressions with Vally.
---

# Evaluate a skill

Start with the decision, the claim that could change it and what would disprove it. Choose the smallest useful check. Review may settle an editorial change. For a defect, reproduce it and check the correction. One failure can refute a guarantee. For reliability or comparative advantage, repeat matched trials across representative cases or narrow the claim. Leave authorship and delivery to the caller.

## Choose the questions that matter

- **Discovery** — Verify what the host exposes. Pair an unnamed natural request with a nearby negative and a working explicit control. Allow guidance in all three. To isolate registration, keep the same sources accessible. To test simplification, remove only the guidance in question.
- **Consumption** — Trace successful reads, including recovery after failed lookups. A bundled read can suffice without standalone activation. Distinguish skipped references from missing telemetry. A read alone says nothing about adherence.
- **Execution** — Invoke explicitly to isolate conformance. Check who did what, with what result and on which revision or patch. A later reviewer pass can verify the same patch but cannot count as the implementer’s action. Where authority matters inspect attempted writes, using a recording substitute if needed.
- **Outcome** — Can the intended user complete the task? For consequential transfers, compare each handoff with the governing decisions. Identify what was lost and what remains recoverable before judging harm. Give a fresh recipient only the handoff and permitted artifacts. Vary the checkout independently of the recorded revision and include plausible unrelated context. Observe which rules they apply, how they verify the checkout and their first safe step. Credit justified uncertainty about requirements or authority.

Before trusting a check, predict how a known counterexample or a change to one decisive fact should affect the judgment. Check both versions. Fix missed failures or false alarms before proceeding.

## Using Vally

Reuse the target repository's scenarios and setup. For an important gap, propose the smallest native stimulus and expectation. When authorized, version them alongside the skill. Keep outcome criteria portable and host-specific trace checks separate.

Use GitHub Copilot via Vally by default. Check the installed command's `--help` for flags. Confirm account, allowance, model, tools and execution limits before live runs or model grading.

- `vally lint -e eval.yaml` checks the spec.
- For skills staged under `skills/`, run `vally eval -e eval.yaml --agent copilot-sdk --skill-dir "$PWD/skills" --output jsonl > run.jsonl` with the repository's run limits. Omit `--skill-dir` if `agent_environment.skills` already declares all intended skills.
- Recheck saved trials with `vally grade -e eval.yaml --output jsonl < run.jsonl`. Deterministic graders can run offline. Check execution status before interpreting failed assertions. Preserve the workspace or diff when repository state matters. A trajectory alone cannot verify it.
- Use `vally experiment` for controlled variants or `vally compare` for compatible runs. Compare absent, released and candidate guidance where relevant. Match inputs, tools, authority, model and host settings. Use Codex selectively to probe portability.

## Compare guidance

Before trials, define expected judgments, harmful errors and equally valid alternatives. Give evaluators identical evidence without the key. Have independent reviewers assess the task and complete anonymous answers for decisions, reasons and shared omissions. Allow ties. Then reveal variants, activation and effort. Report regressions and false positives. Check traces and conditions before attributing differences. Report what succeeded or failed on the original host alongside controlled replays, even when activation failed. Compare quality, authority and effort (calls, corrections, time or cost) separately.

Recommend adoption, retention, revision, simplification, retirement or more evidence. Distinguish structural checks, observed behavior and later real-world outcomes. Flag simulations, unrun cases and ambiguity. State what remains uncertain and which next check could change the decision.
