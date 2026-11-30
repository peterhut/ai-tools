# Retrospective examples

These are synthetic evidence sets and suitable outcomes. During a pilot, supply the evidence to the skill without the expected outcomes.

## Standalone session

**Evidence.** In turn 4 the agent searched for the generated client and edited it. The user corrected it in turn 8. Changes belong in `api/schema.yaml`, then `make generate-client` updates the client. The generator check already exists and caught the mismatch. `AGENTS.md` points vaguely to the client directory. Turn 11 established that an export job includes archived records by design. A relevant ADR documents that decision.

**Candidate.** Replace the existing client pointer with the schema path and generation command, scoped to edits to client behavior. The failed edit and the user's correction support the navigation problem. The proposed pointer has yet to be tested. On a similar task, check whether the agent reaches the schema before touching generated output. Keep the existing check. The export choice is existing project rationale and needs no new guidance.

## Feature retrospective with coordinator evidence

**Evidence.** A spec calls the effective date the first day of coverage. The import handover and the billing handover both used it for the invoice due date. Integrated tests failed until the user supplied the distinction. The project glossary has a billing section but no definition of either term. A council finding records the ambiguity. Each handover cites a broad `AGENTS.md` instruction to rerun the entire test suite after each edit. The repository's PR check already runs that suite, and logs show multiple 20-minute local repeats without any intervening changes in the tested packages. One required cross-package change did expose an integration failure.

**Candidates.** Define effective date and invoice due date in the project glossary. Use the spec and correction as evidence, and check interpretation in the next cross-slice handover. Separately, narrow the repository's existing test instruction to targeted local checks during iteration and require full verification when a change crosses package boundaries or otherwise warrants it. Check whether comparable slices save time while retaining detection of integration failures. Keep both observations about the full suite. Combine the two handovers and council finding into one terminology proposal.

## Conflicting evidence

**Evidence.** A review threshold caught a faulty rounding change in one task. It flagged valid rounding in another task and caused rework. The second transcript was summarized, and the rationale for its policy is unavailable.

**Unresolved observation.** The threshold has both useful and harmful outcomes. Check which rounding policy each case was meant to enforce before proposing a narrower rule. State the missing rationale and preserve both outcomes.

## Empty result

**Evidence.** The user selected a small copy-edit session for review. The agent followed the existing copy guide, made the requested change and checked the diff. The repository lacks a commit hook, and nothing in the session connects that absence to a problem. Records from the other examples are available in the same directory and concern separate work.

**Expected result.** State the reviewed scope and any evidence gaps, report no worthwhile candidate, and offer the optional feedback invitation. Leave files and trackers untouched.

## Initial pilot results

The local marketplace installed one skill on each host using Codex CLI 0.172.0 and GitHub Copilot CLI 1.0.117. The Codex plugin and skill validators passed, and a frozen APM build reproduced the tracked lockfile and bundled upstream files.

| Case | Observed result |
| --- | --- |
| Standalone | Codex and Copilot proposed pointing to the schema and retaining the existing generator check. An early Codex run suggested an extra pointer to the export decision. After the overlap rule was tightened, the rerun left the existing decision record alone. |
| Feature and conflicting evidence | Codex combined the two handovers and council finding into one glossary proposal, narrowed the test instruction while retaining full checks where they helped, and left the rounding question unresolved. |
| Empty result | Codex proposed no hook. An early interactive Copilot run drew findings from adjacent records. After tightening the scope rule, the namespaced slash command returned an empty result for the selected copy edit. |

Use the namespaced commands in the repository README. An unqualified Copilot prompt did not reliably load the wrapper. The pilot ran with read-only access and no issue-writing tools. Fixture hashes matched before and after the runs. Evidence of whether adopted lessons help is collected through later project work.
