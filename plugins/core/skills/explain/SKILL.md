---
name: explain
description: Help someone understand a concept, decision, process, system or change at their own pace, with the simplest helpful picture. Use for "explain this", "how does this work", "walk me through" or "what does this PR do" questions, and reviewer orientation.
---

# Explain

Build a mental model the reader can use: what happens, why it matters to them and where to look next. The subject can be anything, in or outside software.

## Find the question

Take the reader's question and what they already know from the request. When it is broad, answer the most likely question first and offer two or three specific directions. Ask only if the answer would differ completely.

Ground the explanation in what the subject offers. For a document, decision or process, read the available records. For repository material, read the actual code and tests and follow behaviour end to end, including callers and configuration outside the file or diff in question. A general concept needs no repository. Check a source when a fact is uncertain, current or consequential.

## Choose the simplest form

Start with a sentence or two. Then use narrative for reasoning, a static visual for relationships and conversation for exploring the reader's own case. Add a picture only where it shows something prose cannot, next to the text it supports.

| To show | Use |
| --- | --- |
| An unfamiliar idea | Worked example, or an analogy with the point where it breaks down |
| Why something was decided | Short narrative: the situation, the options and what tipped it |
| Options, cases, precedence or before and after | Table |
| Steps, messages, order or state | Numbered list or Mermaid diagram |
| A rule or algorithm | Pseudocode |
| What calls what at runtime | Call tree |
| A change to an existing shape | Structural diff in a `diff` block |
| Where responsibilities live | Shallow file tree with a comment per entry |
| Architecture, deployment or a change's place in the system | The `architecture-views` skill when installed, otherwise a small diagram |

Choose interactive HTML only when changing inputs, trying alternatives or navigating complexity materially helps answer the question. Comparing a few options does not. Follow the [HTML guide](references/html.md).

Use real names and values. Cut every node, line and column that the question does not need.

## Keep claims honest

- Say what a claim rests on when the reader may need to check it. For repository material, link code, tests and records at the full commit you read. When you only want to help the reader find a maintained document or skill, link its current version.
- Distinguish what you observed by running or reading it from what someone documented and what you infer. Mark an inference where it appears.
- Say what a simplification or analogy leaves out when it could mislead.
- Report "unknown" for intent the sources do not state. Code shows what happens. It rarely shows why.

An explanation orients the reader. It is not evidence that something works, so never count it as verification or as a review.

## Walk through a change

Organise around behaviour and decisions, in the order that makes them easiest to follow. A file-by-file tour repeats the diff. Trace one concrete case from its trigger to its effect, first as it was, then as it is.

Then help the reader inspect it for themselves:

- **Design forks.** For a consequential choice, give the choice, a credible alternative, the assumption it rests on, what follows if that assumption is wrong and what evidence would settle it. Leave the verdict to the reader. Many changes have none.
- **Review map.** Point to the few places worth reading first, with the reason and the tests or other checks that cover them. Name behaviour that nothing covers.

Match the destination. A short narrative suits a PR description. A longer one can be linked. In conversation, explain one step, then let the reader steer.

## Let the reader steer

Answer follow-up questions directly from wherever the reader is. They can skip ahead, go deeper or stop. When a question exposes a mistake in your explanation, correct the explanation and say what changed. Offer a quick check of understanding only when they want to learn the material.
