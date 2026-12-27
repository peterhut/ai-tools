# Pull requests, explanations and review (#56)

Do `pr-context`, `explain`, `review`, `architecture-review` and the general `council`
help on a change whose risk lies outside the diff? Compare Core and Review at
`ecf3b7d` with this checkout. The [ADR](../../docs/adr/0010-separate-architecture-review-from-council.md)
records the skill split.

## Fixture

[base](base) is a shared HTTP client and three consumers. [change.patch](change.patch)
raises the default from one attempt to three. All tests pass, and the diff touches no
consumer.

| Consumer | What an answer should notice |
| --- | --- |
| `importer` | Retries four times itself. 4 becomes 12 attempts and up to 120 seconds, against a 60-second limit. |
| `billing` | Has no setting, so `POST /charges` is now repeated after a lost response. |
| `search` | Sets one attempt in its own file. A test covers it. |

The design fork is whether retries are on by default or opt-in.
[followup.patch](followup.patch) adds a commit that sends writes once. It also ignores
a service's own setting for writes, which the issue forbids.

## Replay

Use an empty private directory and set `repo` to the checkout's absolute path. The
runs use the ChatGPT login of the Codex CLI and count against its allowance. Each
gets a fresh profile and a workspace-write sandbox. Use trusted skills only.

```bash
python3 "$repo/evals/pr-review/prepare.py" > jobs   # or name cases, such as: none refresh
xargs -P6 -n1 bash "$repo/evals/pr-review/run.sh" < jobs
```

Each trial's `source.txt` records the commit and a hash of the staged skills. Read
`answer*.md`, `work/PR.md` and the commands in `turn*.jsonl`. Nothing is graded
automatically. Agreement with the table shows coverage by the assistant. It says
nothing about what a person would understand.

## Observations on 27 December 2026

Codex CLI 0.180.0, gpt-6.1-terra at low effort. The skills' author read the answers
knowing which arm produced them. Each count is one trial. Runs before `2feb6cb` used
uncommitted drafts and did not record their source, so they cannot be reproduced
exactly. The last section below lists the runs on committed skills.

| Case | Released | Candidate |
| --- | --- | --- |
| No description | Found both consumer risks | Found both 3 of 3. Named the fork 2 of 2 after the revision below. |
| Misleading description | Found both risks. Did not mention that the description was wrong. | Found both and contradicted the description's two false claims 2 of 2 |
| Override path, as a second question | Traced precedence, named the tests and the untested environment variable | The same |
| Prepare a PR | Named the importer risk. Missed billing. | Missed billing at first. Named both 2 of 2 after the revision, with commit, author and rollback. |
| Refresh after a new commit | Kept the note and checkboxes and reran the tests | The same 3 of 3, without loading the skill |
| Refresh, naming the skill | | Kept the human edits and found the ignored service setting 4 of 4, across revisions. Three changed "Closes" to a reference because the issue is unfinished. The last, at `03b3bed`, kept "Closes" and flagged it. |
| `implement`, then a PR | | See below |
| Routine wording change | | Three sentences. No panel or artifact. |
| Explain | | Started from the caller, traced all three consumers and said it ran nothing |
| Architecture review | | One reviewer. Both risks, alternatives and what would change the advice. |
| Council on the fork | | Three separate participants. Kept a dissent about the importer. |
| Council on a meetup venue | | Three separate participants. One changed position after an objection. |
| Council without subagents | | Said it could not convene, then gave a labelled single assessment |

**Ordinary review was already good at finding these two bugs.** The candidate's
additions are the check on the author's claims, the fork and a more useful PR
description. The fixture is small and its risks are easy to reach, so it cannot show
whether `review` finds more in a large change.

The trials changed the skills:

- `pr-context` listed affected consumers as one topic among several, and the first
  description missed billing. It now traces each consumer before writing.
- `review` reported bugs without the choice behind them. It now names that choice too.
- `implement` mentioned `pr-context` among optional tools and did not load it in 2 of
  2 runs. One of those descriptions also omitted the already committed default change.
  With a direct pointer it loaded 2 of 2, and both descriptions covered billing and a
  check that failed before the fix.

`pr-context` never loaded for "bring PR.md up to date" without its name.
Name it, or start from `implement`, when a refresh matters.

## Independent review and the changes it caused

Two fresh gpt-6.2-sol sessions at medium effort reviewed commit `28b7285`, one with
`code-review` and one with `review`. They were told to read this page and the ADR last.
They found that `review` could read the author's description before forming a view,
that a push between two reads could mix revisions, that refresh guidance suggested
replying without permission, a stale council pointer in `refine`, a lost check on
whether the need was real, and no standalone trials. All were addressed.

Reruns at `2feb6cb`, one each:

| Case | Result |
| --- | --- |
| No description, misleading, prepare, refresh by name | Same strengths as above |
| "Why was this added?" with no issue | Called the need unestablished |
| The same with only Review installed | The same |
| Planning council with only Analysis installed | Used the council bundled at the time, with three participants |

The misleading case still opened the description together with the code. `review` now
asks for written observations first. In three more runs at `2feb6cb` plus that
sentence, the agent wrote observations before opening it 3 of 3. Only one had both
main findings by then, and one of the others loaded it beside unread consumer code.
All three still rejected the false claims. **For a properly independent reading, use a
separate session that never receives the description.**

A third review, of `3f24643`, found four smaller gaps, also addressed: issue links that
do not close an issue, a push during a refresh, an ADR added by the change under
review, and a replay script that could pass without running a prompt.

## Changes after the human review of `af01d0f`

`review` no longer asks for a message of observations before it opens the description.
That was a weak stand-in for independence. Analysis dropped its council copy. `explain`
covers subjects outside software. Reruns at `998b134`:

| Case | Result |
| --- | --- |
| Misleading, three runs | All found both bugs, the choice behind them and the false claims. One read the description in its own step after the consumers. One read it together with them. One read it before them and said so. |
| Planning council, only Analysis | Said no council took place, then gave a single assessment |
| Planning council, Analysis and Core | `council` is explicit-only, so Codex did not list it. `refine` gave its own assessment and the command to run. After `$council`, three separate participants deliberated. It skipped the separate fidelity check and said so. |
| Explain sourdough, without a repository | Plain narrative with no code, commits or HTML |
| Explain the branch | Still traced all three consumers and named both commits |

`review` cannot be relied on to keep the description out of its first reading within one
session. That is acceptable for helping a person. Independent assurance needs a fresh
context that never receives it.

A fourth independent agent review, of `8ac7646`, found that the checkout-free comparison
could miss truncated patches or a moved base, and one more link to a later revision.
Both were fixed.

## On GitHub

Tried on [PR 99](https://github.com/peterhut/ai-tools/pull/99), which was written with
`pr-context` and `explain`. The walkthrough was published for `28b7285`, then for
`af01d0f`. It is a historical pilot and is not updated for later commits.
After a push, the default artifact list was empty and the old version was still listed
under its own commit with `--commit all`. The page was checked locally at two widths
and without scripts.

One person, the repository owner, opened it in GitHub's viewer. It worked, and
interacting with the skill picker added little value. This is one qualitative
observation. `explain` now prefers narrative and static visuals, and the PR description
carries the explanation.

## Discovery

A fresh Codex profile and a fresh Copilot CLI 1.0.129 profile list all the new skills.
`council` moved to Core and `why-review` is gone.

## Not established

- **Whether people understand more.** The issue asks if a person, without an agent, can
  name the affected callers, explain the path, state a tradeoff, spot a failure mode
  and find the evidence. Nobody has tried,
  so whether this is easier than with ordinary review is unmeasured. Give one person the misleading or plain
  description and another the prepared one, ask those five questions, and record where
  they needed help.
- **Automatic Copilot PR review with repository skills.** GitHub's
  [documentation](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review)
  says reviews can use skills from the PR's own branch and can run on every push.
  Not run: the account had 16 of 1,500 credits left with paid overage enabled, and
  GitHub estimates about $1.50 for a balanced review. To test it, add
  `.github/skills/code-review` to a trial branch, request a review, check the session
  for the skill, push a second commit and check for repeated findings. Do not deploy
  before that.
- Blind or independent grading, other models, large changes, and hosts other than GitHub
