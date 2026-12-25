# Engineering

Shared language for authors and reviewers. The definitions draw on Matt Pocock’s
[Codebase Design](https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md)
and [To Tickets](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md).
Choices about design, sequencing and decision authority belong to the relevant project.

## Language

**Module**:
A unit with an interface and an implementation, at any scale from a function to a package.

**Interface**:
What a caller needs to know to use a module correctly, including constraints on inputs,
ordering, configuration and failure behaviour. Changing the meaning of an empty result
can break a caller even when the signature stays the same.

**Implementation**:
The code that provides the behaviour behind an interface.

**Seam**:
A point where behaviour can be varied without editing the code that uses it.
For example, a consumer can select a package through configuration.

**Adapter**:
An implementation that fills a particular role at a seam. A test double and a live
client can each serve as an adapter for the same lookup interface.

**Vertical slice**:
A narrow behaviour that works end to end across the layers it touches, such as a new
field carried from storage through an export to its reader.

**Regression test**:
A test that reproduces a previously observed defect and detects its return.
For example, a round trip through a writer and reader can expose a lost final row.

**Integration test**:
A test of modules working together through their interfaces. The same round trip
can be both an integration test and a regression test.

## Relationships

[Adaptive Implementation](../adaptive-implementation/GLOSSARY.md) owns **implementation slice**,
**integrated change** and **integrated review**. A vertical slice can be an implementation
slice. Adding backwards-compatible support to a reader alone can also be an independently
verifiable implementation slice, even before a writer produces the field.
