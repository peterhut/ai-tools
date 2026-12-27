# Review

Understanding a change, checking it and deciding whether to accept it.

## Language

**Orientation**:
Building a mental model of what changes, how it works, who is affected and where to
look. It earns no verification credit.

**Inspection**:
Checking an implementation against requirements, standards and actual behaviour.

**Judgment**:
A person's decision whether to accept a change with its tradeoffs and remaining
uncertainty.
_Avoid_: Verdict when referring to an assistant's recommendation

**Walkthrough**:
A guided explanation of a change organised around behaviour and decisions. It can be
a short narrative in the PR, a visual artifact or a conversation.

**Design fork**:
A consequential choice with a credible alternative, the assumption it rests on, the
consequence if that is wrong and the evidence that would settle it.

**Review map**:
The few places in the code and tests worth inspecting first, with the reason for each.

**Evidence revision**:
The commit a check or explanation was produced on. It stays with the evidence when
the PR moves on.

**Independent brief**:
Requirements, constraints and code for a reviewer, with the author's rationale and
claimed results held back until the reviewer has recorded their own observations.

**Architecture review**:
One reviewer's assessment of whether a proposed or implemented design is
proportionate to the qualities the system needs.

## Relationships

A reviewer can start with any of these and move between them. [Council](../council/GLOSSARY.md)
is independent deliberation on any consequential question and can follow an
architecture review that stays contested. [Architecture Assessment](../architecture-review/GLOSSARY.md)
concerns long-term maintainability and stays outside routine review.
Design fork is adapted from [HVE Core proposal #1946](https://github.com/microsoft/hve-core/issues/1946).
