# Interactive HTML

A page is worth making when the person will change something on it and that change matters to the next step. Reading alone belongs in the conversation.

## Assumption map

Use this to choose what to test when several beliefs carry the decision. Copy the [template](../assets/assumption-map.html) and replace the JSON inside `<script id="map-data">`. Keep the rest of the file as it is.

```json
{
  "title": "Dependency dashboard",
  "question": "What would help teams stay current?",
  "assumptions": [
    {
      "statement": "Developers learn about updates too late",
      "evidence": "Named in the request. No incident described yet.",
      "source": "assumed",
      "uncertainty": 8,
      "impact": 9,
      "test": "Ask three developers to walk through their last upgrade",
      "change": "They knew in time and got stuck on the migration"
    }
  ]
}
```

- Write four to eight beliefs that could be wrong, covering the need, the proposed response and what it takes to run it.
- `uncertainty` and `impact` run from 0 to 10 and compare the assumptions with each other. Give every assumption a different `uncertainty` and a different `impact`, so the map helps someone choose even when little is known. Rank uncertainty by how little supports the belief, and impact by how much the choice would change if it were wrong. The evidence text says how strong the support really is. The person corrects your placements.
- `source` is `observed`, `reported`, `assumed` or `generated`. `test` and `change` are optional suggestions for a cheap check and the result that would change the decision.
- Write `<` in text as `\u003c` so it cannot end the script block.
- Leave the choice of what to test to the person. The page starts with nothing chosen.

Save the file where the person can open it, outside version control unless they ask otherwise. Tell them to drag or edit the assumptions, choose one to test, then copy the summary back into the conversation.

The pasted summary replaces your earlier map. Entries marked as changed are the person's judgment. Entries marked unchanged are still your suggestions. Continue with the experiment they chose, keep the ones listed as not chosen for later, and point out when the edits change the framing.

## Other exercises

To compare alternatives or let someone try a rough concept, write one self-contained page that:

- opens from disk without network access, with styles and scripts inline
- lets the person change what matters by pointer, touch and keyboard
- inserts supplied text as text, never as markup
- shows a plain-text summary that follows every edit and can be copied by button or by hand
- labels generated content and looks rough enough to criticise

## Check it

Open the page in a browser when one is available. For the assumption map, check that your data appears without an error notice. For your own page, make a change by each input method, copy the summary and compare it with what the page shows. Without a browser, say the page is unverified.
