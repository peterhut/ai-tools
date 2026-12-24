---
name: evaluate-skill
description: Design or run evaluations and interpret saved evidence when creating, materially changing, simplifying or considering retiring an agent skill. Check discovery, usefulness and regressions with Vally.
---

# Evaluate a skill

What decision could the evidence change? Before comparing answers, describe what a good result must accomplish, what would count as harm and which alternatives are equally valid. Design cases, reassess saved answers or run authorized trials as needed. Leave authorship and delivery to the caller.

Choose checks that matter to the decision.

- **Discovery** — Try a natural request and a nearby out-of-scope request without naming the skill. Verify what the host exposes. Separate availability, recorded activation and observed reads. Missing telemetry leaves activation unknown.
- **Conformance and effectiveness** — Invoke explicitly to isolate adherence. Judge separately whether the result solves the user's problem. Vary decisive evidence or transfer the task to another context to expose rote answers.
- **Scope and efficiency** — Look for omitted safeguards, extra work and unauthorized actions. Compare corrections, calls, time or cost separately from quality.

## Using Vally

Reuse the target repository's scenarios and setup. For an important gap, propose the smallest native stimulus and expectation. When authorized, version them alongside the skill. Keep outcome criteria portable and host-specific trace checks separate.

Use GitHub Copilot via Vally by default. Check the installed command's `--help` for flags. Confirm account, allowance, model, tools and execution limits before live runs or model grading.

- `vally lint -e eval.yaml` checks the spec.
- For skills staged under `skills/`, run `vally eval -e eval.yaml --agent copilot-sdk --skill-dir "$PWD/skills" --output jsonl > run.jsonl` with the repository's run limits. Omit `--skill-dir` if `agent_environment.skills` already declares all intended skills.
- Recheck saved trials with `vally grade -e eval.yaml --output jsonl < run.jsonl`. Deterministic graders can run offline. Check execution status before interpreting failed assertions.
- Use `vally experiment` for controlled variants or `vally compare` for compatible runs. Compare absent, released and candidate guidance where relevant. Match inputs, tools, authority, model and host settings. Use Codex selectively to probe portability.

Give independent reviewers the task and complete anonymous answers first. Ask what all answers missed or did unnecessarily, allowing ties. Reveal variants, activation and effort afterward. Investigate suspected regressions against the traces and conditions before recommending edits.

Recommend adoption, retention, revision, simplification, retirement or more evidence. Distinguish structural checks, observed behavior and later real-world outcomes. Flag simulations, unrun cases and ambiguity. State what remains uncertain and which next check could change the decision.
