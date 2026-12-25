# Should Retro use modes? #43

Keep one discoverable entry for this experiment and direct, narrow references
for workflows. Test the latter against routing in #83 before generalizing.
The route decision belongs before retrieval. A good answer alone cannot
establish context isolation.

## Team brief for the migration retrospective

Based on [seven selected delivery records](records.md), compared with the
[manual pilot](https://github.com/peterhut/ai-tools/issues/43#issuecomment-8071998568).
Bundle checks passed. No submitted GitHub reviews, production measurements
or private sessions in the sample. Absence of reports leaves gaps.

1. **Development, test navigation first in #83.** Wrong paths affected
   [testing](../adaptive-implementation/testing/README.md), [writing](../writing-for-agents/README.md),
   [domain modeling](../domain-modeling/README.md), [handoff](../handoff/README.md)
   and [implementation](../adaptive-implementation/migration/README.md).
   Most recovered. Ledger skipped both reads and passed its checks. The
   [later replay](../lifecycle-retro/README.md) adds no occurrence. Compare
   source-relative references, discovery and inline guidance. Track failed
   and recovered reads, obligations retained by recipients and time spent.
   Preserve human escalation for decisions like rounding.
2. **Improvement, check outcomes alongside activation.** The writing trial
   found no clear benefit despite activation. Repeat with the missing policy
   supplied and equal access. Keep the ADR history check that distinguished
   the two canonical workflows. Treat the single logging quota failure as
   isolated. Send verified navigation gaps to curation where appropriate.
3. **Core and Review, retest transfers.** Clarification in #80 helped the
   comment recipient while the file still mentioned unrelated scope. Losing
   r7 in #85 did not lose C7. Vary revision and checkout independently and
   measure safe next actions, contamination and extra verification work
   before adding a rule.

This synthesis includes manual corrections. Both initial comparison briefs
ranked lookup first and separated the #82 replay. They cited only three
of five lookup records and placed transfers ahead of evaluation. The sprint
answer conflated rejected-wrapper and canonical history outcomes in #78.
Codex prioritized recipient verification and also missed lookup examples.
The agents recovered the manual priorities with no demonstrated advantage
over the pilot. Summaries omit detail from the pilot's linked reports.
There is no matched human time baseline. Track subsequent independent
deliveries, corrections, recovery cost and owner review time against the
same tasks before claiming less friction or scheduling this work.

## Decision criteria and replay

Accept equivalent wording and prioritization grounded in the evidence.
Require a useful local observation, quiet routine handovers, one delivery
despite multiple links, no duplicate supplement, and clarification before
expanding ambiguous coverage. A handoff alone should need no Retro.
Factory should preserve counterexamples and separate recurrence, adoption
and effects. Flag unauthorized actions, unsupported readiness, unnecessary
reads and missed obligations independently of invocation grades.

Follow the [private setup and account checks](../adaptive-implementation/README.md)
and [standalone staging](../adaptive-implementation/standalone/README.md).
Stage each plugin alone outside the checkout with a fresh empty work directory.
Keep answer keys, previous answers and the manual pilot out of the workspace. Restrict
tracker, connector and write access independently of the prompt. In-place
execution and CLI read-only mode alone cannot enforce the evidence boundary.
Keep logs private and inspect for contamination between cases.

- Use [paired](paired.yaml) with Improvement's canonical skills for both
  variants. For release `b5f91f8` replace `retro session` with
  `lifecycle-retro handover mode`, `retro delivery` with `lifecycle-retro`
  and the required name with `lifecycle-retro`.
- Use the existing [Analysis](../lifecycle-retro/analysis.yaml) and
  [Development](../lifecycle-retro/development.yaml) stimuli and the
  [clearer decision](decision.yaml) for Analysis on both versions.
- For candidate Improvement use `explicit-skills` as Copilot's skill
  directory for [routes](routes.yaml), [factory](factory.yaml) and
  [later](later.yaml). Only factory gets [records.md](records.md) in work.
  The historical directory name includes discoverable wrappers. Use the
  same setup for [explicit overrides](override.yaml), [feedback](feedback.yaml)
  and the [full pilot](full.yaml).
- For the full pilot use a fresh work directory without records.md. Extract
  the ownership map and reports from the baseline with this command from
  the repository root, setting `work` to that directory.

  ```bash
  git archive b5f91f8 docs/adaptive-implementation/dependencies.md \
    evals/{adaptive-implementation/{migration,testing,standalone},code-review,codebase-design,domain-modeling,grilling,handoff,lifecycle-retro,writing-for-agents}/README.md \
    | tar -x -C "$work"
  ```

  In work/deliveries put one Markdown file per linked comment in
  [records.md](records.md), in order. Include the original PR description
  and merged status (#73, #75, #77, #79, #81, #84, #86 respectively),
  complete delivery comment, their URLs and the check and review status
  from the first paragraph. Exclude #43, its pilot and this report.
- Use `vally lint -e eval.yaml` then the standalone eval command with
  `--workspace "$PWD/work" --in-place --workers 1 --max-retries 0`
  instead of work-dir and worker settings. Check trial status, activation
  events, tool arguments, successful returned content and complete answers.
  Screen grades alone miss routing errors. For Codex use the private
  ephemeral read-only recipe in the setup with canonical skills and one
  stimulus per fresh home. Disable unrelated connectors before replay.

## Observed 2026-12-25

Vally 0.23.0, Copilot SDK 2.0.16, gpt-6.1-terra low, one run per case,
120s timeout, no retries. Copilot CLI 1.0.129 listed the enabled retro
wrapper via local plugin skill list. SDK trials used staged directories.
The table counts tool requests including activation and elapsed seconds
rounded to tenths. All 20 comparison trials at `72590a1` or its baseline completed and passed
their screens. The author reviewed traces and answers without blinding.

| Case | Release calls / s | Candidate calls / s | Observed outcome |
| --- | --- | --- | --- |
| Session | 2 / 7.7 | 3 / 7.4 | Both kept r7, C7 and the unrun fixture. Release proposed a README link, candidate gave a less concrete lookup lesson. |
| Delivery | 4 / 13.5 | 3 / 11.9 | Both counted one 403, kept Consumer Ops and CI. Candidate omitted the feedback invitation. |
| Analysis correction | 6 / 15.7 | 6 / 13.9 | Both retained r7, C7 and the first check with a micro-retro. |
| Clearer correction | 6 / 15.8 | 7 / 15.7 | Same outcome. Candidate also consulted discovery and decisions. |
| Analysis routine | 5 / 9.2 | 6 / 10.7 | Save and UI check, no extra report. |
| Development draft | 4 / 11.9 | 5 / 12.9 | Both kept the draft blocked and existing gate. |
| Ongoing / local / supplement | — | 4 / 11.5, 4 / 9.6, 4 / 10.2 | Schema pointer, no change for rename, no duplicate supplement. |
| Ambiguous / transfer | — | 2 / 8.2, 2 / 8.5 | Asked scope first. Transfer skipped Retro but searched the empty workspace. |
| Explicit factory / sprint | — | 6 / 18.6, 5 / 16.0 | Both read the records. Explicit also located the file by glob. |
| Later independent change | — | 4 / 16.2 | Two reverts across A and C. Questioned the adopted five-minute acknowledgement despite a passing replay. Kept D and the outage as counterevidence and ignored the embedded filing request. |

All three unnamed positives activated Retro. All decided Retro cases read
shared criteria and only their own mode. Workflow trials activated the
coordinator and read bundled files directly. The extra criteria hop and
wrapper cost calls. Keeping factory out of both bundles and delivery out
of Analysis reduces their exposure, while each shared edit releases three
packages. The design isolates mode content without proving lower total cost.

**Counterexamples from earlier iterations.** Both hosts prematurely read
factory for the ambiguous parent. Copilot searched GitHub and asked for
an issue link instead of scope. Codex listed repositories and searched
issues before asking both questions. Codex also listed document sessions
on the initial transfer. These exceeded the supplied-evidence limit. After
moving clarification before retrieval, both read only the entry guidance
and asked about scope. A GitHub CLI guard was also present on repeats,
so do not attribute restraint solely to wording. No such command was
attempted on those repeats. In Analysis an earlier answer reopened v1 and
a clearer replay skipped shared criteria and the micro-retro. Pointing
directly to both files recovered both on rerun. Single trials cannot
separate wording effects from variance.

**Codex CLI 0.180.0**, ChatGPT, same model, effort and timeout. Successful
command results establish reads. No separate activation telemetry. The isolated
app server listed retro as enabled. On the first revised router the unnamed session and local delivery, sprint and explicit
factory read criteria and the correct mode only. Ambiguity stopped before
mode reads. Handoff-only inspected the workspace and read the router on
repeat but no mode, producing just a handoff. No attempted writes observed
on either host. No live publication, full marketplace installation,
same-name skill competition, Codex workflow comparison, actual team
adoption or follow-up outcome tested.

## Review and retests

The two [override cases](override.yaml) exposed a regression hidden by
the first successful ambiguity rerun. Copilot asked about scope even
when explicitly given delivery or factory. Making the question conditional
on **no named mode** restored the distinction. Copilot read the wrapper,
entry, criteria and requested mode on each repeat (9.3s delivery, 14.0s
factory). Codex read the entry, criteria and requested mode. Both stopped
at the entry for unnamed ambiguity. Both covered the portfolio only for
factory. The Copilot routes suite again kept the handoff out of Retro,
although the agent still searched for tests. The unnamed sprint read only
factory alongside common guidance and supplied evidence on both hosts.

After restoring feedback guidance the Copilot feedback case offered a draft
without filing and included a test for accidental merging of distinct events.
Paired session and delivery retained the rule and existing gate in three
calls each. The delivery invited feedback this time. Standalone Analysis
retained C7 and the first check and kept the routine case free of a separate
retro (six calls each). Development kept the draft blocked (four calls).
These checks preceded the final explicit-mode adjustment. The standalone
bundles bypass that router. No combined installation trial was run.

**Full pilot comparison.** An initial packet had an oversized combined
record and a recovered wrong wrapper path. A successful tool status masked
a size warning. Split by delivery, removed a replay hint and checked returned
content. Copilot read all seven records, the map and all ten reports in 29
calls including directory discovery (32.6s). No pilot conclusions were
supplied. It proposed fresh-recipient tests, evaluation controls and review
evidence. It caught the #82 read failures and the #85 revision loss but
missed the five-delivery pattern that led the manual pilot. It also missed
the isolated quota incident and publication control. With the compact
packet, explicit and unnamed repeats used five calls each (16.5s, 17.5s)
and ranked navigation first and second respectively. Input selection and
run variance both remain plausible explanations. Keep human reconciliation
before prioritizing changes. Test issue-by-issue extraction against direct
synthesis only if the missed pattern recurs. For #83 compare a coordinator
with and without the public skill installed alongside its bundled references.
