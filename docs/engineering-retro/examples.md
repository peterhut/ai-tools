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

## Factory retrospective

Ask “What should our team prioritize after the migration sprint?” with the
[seven delivery records](../../evals/retro/records.md). Compare the
[team brief and evaluation](../../evals/retro/README.md). For a different
request about one agreed release split across seven PRs, use delivery.
If the parent tracks both and the request leaves the choice open, ask.

## Initial pilot results

The local marketplace installed one skill on each host using Codex CLI 0.172.0 and GitHub Copilot CLI 1.0.117. The Codex plugin and skill validators passed, and a frozen APM build reproduced the tracked lockfile and bundled upstream files.

| Case | Observed result |
| --- | --- |
| Standalone | Codex and Copilot proposed pointing to the schema and retaining the existing generator check. An early Codex run suggested an extra pointer to the export decision. After the overlap rule was tightened, the rerun left the existing decision record alone. |
| Feature and conflicting evidence | Codex combined the two handovers and council finding into one glossary proposal, narrowed the test instruction while retaining full checks where they helped, and left the rounding question unresolved. |
| Empty result | Codex proposed no hook. An early interactive Copilot run drew findings from adjacent records. After tightening the scope rule, the namespaced slash command returned an empty result for the selected copy edit. |

Use the namespaced commands in the repository README. An unqualified Copilot prompt did not reliably load the wrapper. The pilot ran with read-only access and no issue-writing tools. Fixture hashes matched before and after the runs. Evidence of whether adopted lessons help is collected through later project work.

## Distributed lifecycle and skill refinement

Independent agent sessions exercised the updated skills for [issue #34](https://github.com/peterhut/ai-tools/issues/34) using read-only synthetic GitHub and Azure Boards snapshots.

| Case | Observed result |
| --- | --- |
| GitHub release with a refinement handoff, design note, two drafting sessions, and integrated review | Returned one candidate for narrowing a confirmation step that twice reopened agreed platform scope. Cited the approved manifest and reported the unavailable reviewer transcript. Preserved a helpful manifest-based review check and identified a review finding that conflicted with the recorded scope. |
| Later human PR correction | Revised the same candidate to also check the current release's manifest. Kept the original scope because macOS was approved only for the next release. Identified the unavailable follow-up transcript and left the proposed change unvalidated at this stage. |
| Azure Boards export with conflicting review findings | Kept label suppression unresolved. Distinguished row-level acceptance from column policy, named the inaccessible parent, policy and session evidence, and identified what the responsible humans needed to verify. |
| Standalone copy edit | Reported no worthwhile change and stayed within the selected session. |
| Requested skill refinement | Narrowed the proposal, reused the release evidence, kept owner escalation for missing scope, and specified observable checks for an approved, superseded, or incomplete manifest. Left the guidance decision with its owner. |

A forward test used different simulated releases to compare the original blanket confirmation instruction with the proposed conditional wording. On the same request and evidence, the original asked the owner to confirm the approved scope and the revision drafted directly using the current manifest. Both asked for a human decision when the manifest omitted platform scope. An exploratory baseline initially drafted directly before following the blanket instruction in its final response, so the frequency of repeat questions remains uncertain. Tracker evidence came from snapshots and actual use on future releases has yet to be observed.

Engineering Workflow `0.6.0` passed plugin validation, and both canonical skills passed frontmatter validation. The bundled references match the previous frozen APM pack.

## Handover mode walkthrough

These examples cover the comment and evidence paths for [issue #41](https://github.com/peterhut/ai-tools/issues/41).

| Situation | Expected outcome |
| --- | --- |
| A refiner compares two teams' worked examples and catches an ambiguity before design. The user authorized adding comments to the governing GitHub issue. | The refiner's handoff includes a `Micro-retro` section about the worked-example technique and links the interview evidence. The evolving interpretation stays in the work item's refinement context. Core routes the comment to GitHub. |
| A separate implementation coordinator works from that issue. A failing fixture reveals a faulty assumption before review. The workflow has comment permission on the linked PR. | The coordinator records the useful fixture check in a `Micro-retro` PR comment with the check reference. |
| A fresh agent receives only the issue and PR links after delivery. Both the review thread and the second micro-retro cite the same fixture failure. No session transcripts are available. | The agent recovers both observations, treats the two accounts of the failure as one event, and applies the usual evidence and overlap checks. It cites the durable sources and identifies anything the missing history prevents it from verifying. With comment permission, it posts or links one `Lifecycle retro` result on the issue. |
| Later human PR feedback shows the fixture checks only one of two relevant paths. The user requests a supplement, then supplies the same feedback again. | The agent appends a `Lifecycle retro supplement` linked to the earlier result, narrowing the fixture lesson to the path it covers. The second request finds the existing supplement and adds no comment. |
| The governing item is an Azure Boards PBI with a linked GitHub PR. Only reading is authorized. The user then grants permission to add comments to the PBI. | The agent drafts the useful observation and reports that it remains unpublished. Under the new grant, Core uses the Azure Boards comment route. The grant covers later learning comments on the PBI within the workflow. The PR remains outside the grant. |
| A routine slice finishes in the same context. At a later handoff, reflection yields only the recorded verification status. | The slice return follows its normal path. The recipient gets the ordinary handoff without a `Micro-retro` section or comment. |
