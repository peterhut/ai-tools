---
name: explain
description: Help someone understand code, a change or a system at their own pace, with the simplest helpful picture. Use for walkthroughs, "how does this work" or "what does this PR do" questions, and reviewer orientation.
---

# Explain

Build a mental model the reader can use: what happens, why it matters to them and where to look next.

## Find the question

Take the reader's question and what they already know from the request. When it is broad, answer the most likely question first and offer two or three specific directions. Ask only if the answer would differ completely.

Read the actual code, tests and records before explaining them. Follow behaviour end to end, including the callers and configuration outside the diff or file in question.

## Choose the simplest form

Start with a sentence or two. Add a picture only where it shows something prose cannot, next to the text it supports.

| To show | Use |
| --- | --- |
| A rule or algorithm | Pseudocode |
| Cases, precedence or before and after | Table |
| What calls what at runtime | Call tree |
| A change to an existing shape | Structural diff in a `diff` block |
| Where responsibilities live | Shallow file tree with a comment per entry |
| Messages between parts, order or state | Mermaid diagram |
| Architecture, deployment or a change's place in the system | The `architecture-views` skill when installed, otherwise a small diagram |
| Something the reader needs to operate, filter or compare | One HTML page, following the [HTML guide](references/html.md) |

Use real names, values and paths. Cut every node, line and column that the question does not need.

## Keep claims honest

- Link each claim that matters to code, a test or a record at a fixed revision.
- Distinguish what you observed by running or reading it from what someone documented and what you infer. Mark an inference where it appears.
- Say what a simplification leaves out when it could mislead.
- Report "unknown" for intent the sources do not state. Code shows what happens. It rarely shows why.

An explanation orients the reader. It is not evidence that the code works, so never count it as verification or as a review.

## Walk through a change

Organise around behaviour and decisions, in the order that makes them easiest to follow. A file-by-file tour repeats the diff. Trace one concrete case from its trigger to its effect, first as it was, then as it is.

Then help the reader inspect it for themselves:

- **Design forks.** For a consequential choice, give the choice, a credible alternative, the assumption it rests on, what follows if that assumption is wrong and what evidence would settle it. Leave the verdict to the reader. Many changes have none.
- **Review map.** Point to the few places worth reading first, with the reason and the tests that cover them. Name behaviour that no test covers.

Match the destination. A short narrative suits a PR description. A longer one can be linked. In conversation, explain one step, then let the reader steer.

## Let the reader steer

Answer follow-up questions directly from wherever the reader is. They can skip ahead, go deeper or stop. When a question exposes a mistake in your explanation, correct the explanation and say what changed. Offer a quick check of understanding only when they want to learn the material.
