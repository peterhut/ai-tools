---
name: stakeholder-views
description: Generate a functional specification, a high-level design (HLD) or an assurance assessment of an existing system or agreed proposal, with claims a reviewer can trace to their sources. Use when someone asks for one of these documents, or whether they can rely on a capability for a stated use.
---

# Stakeholder views

Write a document that lets its reader judge something and discover where it is wrong. It is a view generated from evidence at one revision. The sources stay authoritative, and generating a view approves nothing.

## Choose the document

| Request | Default reader and purpose | Template |
| --- | --- | --- |
| Functional specification | Product owner reviewing current behavior | [Functional specification](references/functional-specification.md) |
| High-level design | Engineers and architects reviewing the existing design | [High-level design](references/high-level-design.md) |
| Assurance assessment | Owner deciding whether to rely on a capability for a stated use | [Assurance assessment](references/assurance-assessment.md) |

Read the one template that fits, then the entries it names in [viewpoints](references/viewpoints.md). A viewpoint is a reusable question, and the template puts viewpoints in order for its reader. For a request that needs a single viewpoint, such as "which rules apply to refunds?", answer with that viewpoint alone.

Describe the checked-out revision unless the request says otherwise. State assumptions that matter, and ask only when the answer would change the result. For an agreed proposal, keep proposed behavior apart from current behavior. Unsettled product choices belong to `refine`, new engineering decisions to `design` and questions that need weighing of alternatives to `research`. Name the open question in the document and continue with the rest.

## Gather and trace the evidence

Read the records of intent (work items, decisions, policies, glossary) and the code, configuration, tests and results that show what happened to it. Follow each statement that could change the reader's judgment to the source responsible for it.

- **Keep three things apart:** what someone intended, what is implemented and what was observed when it ran. Code cannot show approval, and a test's existence cannot show that it passed.
- **Locate sources so they can be found again.** Use the owner's own identifier with a version or date and a precise place, such as a policy edition and clause, an issue comment, or a commit with path and symbol. Write paths relative to the repository root, because a link into your own checkout opens nowhere else. Page numbers and headings can move. If the source has no identifiers, cite its version and best locator and say what is ambiguous.
- **Number sources locally** as S1, S2 and so on, and list each once at the end with its full identity. These numbers belong to this document. Use the source's own identity to refer to it from anywhere else.
- **Match a result to what it ran on.** Compare the content of the tested revision with the one described. Commits with different IDs can have identical content, and then the result still applies. If the content differs, check whether the difference touches the claim.
- **Cite a check only for the case it exercised.** When a scenario combines several, say which part each check covers and which part nothing covers.
- **Let a missing link limit the conclusion.** Say which conclusion it limits. Give a coverage figure only when you know the whole population.
- **Preserve conflicts.** Show both sources, which one has authority over the point and who can settle it. Newer or more detailed does not by itself mean authoritative. When a change replaces part of an earlier agreement, the rest still holds.

## Check what is missing

Sources can expose a wrong statement. They cannot reveal a case the document never mentions. Before delivering, start from a list you did not write, such as acceptance criteria, public operations, validation errors, configuration keys or test names, and account for each item that matters to the reader. Then try one difficult case from start to finish against the document.

## Deliver

Write one self-contained Markdown file outside the repository, or where the user asks. Open with the subject, reader, revision and date, then **At a glance**: the answer to the reader's question and the exceptions, risks and unknowns that could change it. Continue with the template's sections in order and under their given names. Omit a section that has nothing to say about this subject, and scale the depth to what the reader has to judge.

Put a small diagram beside the text where relationships or order are hard to follow in prose. The document must be reviewable without opening anything else. Use `architecture-views` when the user wants to explore interactively.

In the reply, give the file, its At a glance answer and what you could not verify. When a decision depends on the document, suggest keeping that copy with the decision, since a regenerated one can differ.
