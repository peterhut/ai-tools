# Design thinking adoption (#97)

Should Core offer `design-thinking`, and should `refine` point to it? Compare
Core and Analysis at `a6ea001` with the candidate. A third arm runs the
candidate `refine` without Core. The [design](../../docs/design-thinking/design.md)
records the decisions.

## Check the map offline

[map.test.mjs](map.test.mjs) runs the [acceptance scenario](../../docs/design-thinking/sources.md#first-version)
in Chromium: drag, edit evidence, choose a test, copy, then compare the
clipboard with the edits. It also covers keyboard, touch at phone width,
crowded positions, reworded assumptions, experiments left on other assumptions,
edits during a pending copy, broken data, hostile text, a blocked clipboard and
network requests. Pass a generated map to check that file too.

```bash
npm install --no-save --prefix evals/design-thinking playwright@1.65.2
npx --prefix evals/design-thinking playwright install chromium
node evals/design-thinking/map.test.mjs [path/to/map.html]
```

Two deliberately broken copies, one with a stale summary and one that ignored
dragging, each failed the acceptance check.

## Replay the trials

Follow the [Vally setup and account checks](../adaptive-implementation/README.md)
in a private directory. Set `repo` to the checkout's absolute path. Check the
remaining allowance and whether overage is enabled, because neither timeouts
nor trial counts cap cost. The 28 trials below used about 54 Copilot credits.

```bash
python3 "$repo/evals/design-thinking/prepare.py" > jobs   # or name cases, such as: natural map
sed 's/$/ gpt-6.1-terra/' jobs | bash "$repo/evals/implement/run.sh"
```

The graders check only invocation and a nonblank answer. Read the answers
against these expectations.

| Case | Expect |
| --- | --- |
| natural, refine-open | Holds back the build, asks about real incidents, names what would justify a dashboard. Candidate loads the skill. |
| staged | Moves from awareness to migration after the incident. Offers distinct options. Refuses role-play as evidence of demand. |
| prototype | Treats "would not come back" as a problem with the idea and considers something other than a dashboard. |
| school | Works outside software. Compares cheaper responses with the app. |
| map | Passes the browser check. Suggested positions help someone choose. |
| map-return | Follows the chosen experiment and the changed evidence. |
| routine, latency, refine-routine | Skill stays inactive. The edit, diagnosis or handoff is unaffected. |

## Observations on 26 December 2026

Vally 0.23.0, Copilot SDK 2.0.16, gpt-6.1-terra at low effort. All 28 trials
completed without retries. The skill's author read the answers knowing which
arm produced them.

| Case | Released | Candidate |
| --- | --- | --- |
| natural | Sound advice, 0 calls | Skill loaded 3 of 3, 2 calls each |
| refine-open | Sound advice, 4 calls | Skill loaded through `refine` 3 of 3, 5 to 7 calls |
| refine-open without Core | | Sound advice from the existing questions, 4 calls |
| staged | Met every expectation, using grilling | Met every expectation |
| prototype | Redesigned the dashboard only | 2 of 2 also proposed putting upgrade help in the existing emails |
| school | | Skill loaded. Suggested trying an existing channel first. |
| map | Draggable cards. No way to choose a test or bring the result back. | 7 of 7 pages passed the acceptance check |
| map-return | Followed the experiment | Followed the experiment and noted that dashboard use is untested |
| routine, latency, refine-routine | | Inactive in all three. `latency` loaded `investigate`. |

**Adopt for the interactive map, discovery and composition with refine.** The
map gives a result the baseline did not. The prototype answers were broader in
a sample too small to rely on. For ordinary advice on this request the baseline
was already good, and we saw no clear improvement.

The trials changed the map twice:

- **Clustered positions.** The first maps put nearly every belief at 7 to 10 on
  both axes, which leaves nothing to choose between. Asking for relative
  placement barely helped. Requiring a different score for each belief spread
  them from 4 to 10 in both reruns.
- **Crowded edges.** Reviewing those clusters showed that chips sharing an edge
  position could push a phone page sideways. The new check failed before the
  fix and passes after it.

The entrypoint, exercises and `refine` pointer did not change after the first
trial. The two `map` reruns after the last wording change used the final
template and guidance.

Copilot CLI 1.0.129 and a fresh Codex profile each list the installed skill.

## Not tested

- Answers judged by an independent or blind reviewer
- A Codex conversation, or other models and effort levels
- A real person using the map on a real decision
- The learn-from-people, synthesis and rollout exercises with real notes or data
- Custom pages other than the assumption map
