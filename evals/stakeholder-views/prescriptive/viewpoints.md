# Viewpoints

Each entry fixes how to build that part of the document. Use the given representation and columns.

## Context

- **Question:** What is the subject for, who uses or depends on it and what lies outside it?
- **Audience:** Anyone opening the document.
- **Scope:** The subject, its direct actors and the external systems it touches.
- **Sources:** Work items, glossary, entry points, authentication and integration configuration.
- **Relationships:** Actor to capability, subject to external system, subject to owner.
- **Representation:** One paragraph of purpose. A table with columns Actor or system, Relationship, What they depend on, Source. A list named Out of scope.
- **Omission check:** Every entry point has an actor. Exclusions a reader would assume are covered are listed.
- **Stop when:** Each direct actor and external system is named. Leave out their internals.

## Capabilities

- **Question:** What can each actor accomplish?
- **Audience:** Product owner.
- **Scope:** Outcomes an actor recognizes, not screens or functions.
- **Sources:** Acceptance criteria, public operations, user interface, browser tests.
- **Relationships:** Capability to actor, to rules and to scenarios.
- **Representation:** A table with columns Capability, Actor, Outcome, Limits, Source.
- **Omission check:** Every acceptance criterion and public operation maps to a row. Include what an actor can start but not finish or undo.
- **Stop when:** Each public operation is accounted for.

## Rules

- **Question:** Which rules decide the outcome, and who set them?
- **Audience:** Product owner, tester.
- **Scope:** Rules that change what an actor gets.
- **Sources:** Policies, work items and decisions for intent. Validation, domain code and configuration for what is enforced.
- **Relationships:** Rule to authority, to enforcement and to verification.
- **Representation:** A table with columns Rule, Set by, Enforced in, Verified by, Status. Status is Agreed and enforced, Agreed only, Code only or In conflict.
- **Omission check:** Every validation error and default appears. State precedence where two rules can apply.
- **Stop when:** Every branch that changes an outcome belongs to a rule.

## Scenarios

- **Question:** What happens in the normal case, and when it fails?
- **Audience:** Product owner for outcomes, engineer for interactions.
- **Scope:** One normal case and the exceptions that change a decision, three to six in total.
- **Sources:** Acceptance examples, end-to-end tests, entry point and call chain, error handling.
- **Relationships:** Scenario to rule, to runtime interaction and to verification.
- **Representation:** A table with columns Trigger, Steps, Outcome, Rule, Verification, Source, using concrete values. In a high-level design, add one sequence diagram for the normal case.
- **Omission check:** Cover limits, rejected input, partial success, repetition and failure halfway.
- **Stop when:** Another scenario would repeat the same rules and interactions.

## Interfaces

- **Question:** What crosses the boundary, in which form, and who depends on it?
- **Audience:** Engineers and owners on the other side.
- **Scope:** Files, messages, operations and external services.
- **Sources:** Contracts, schemas, parsers and writers, client configuration.
- **Relationships:** Interface to producer, consumer and version.
- **Representation:** A table with columns Interface, Direction, Format and version, Consumer, Compatibility, Source.
- **Omission check:** Every external call and file format appears. State what happens to unrecognized input.
- **Stop when:** Each crossing is listed. Link to the full schema.

## Responsibilities

- **Question:** Which parts exist, what does each one own and what does it rely on?
- **Audience:** Engineers and architects.
- **Scope:** Containers, and the components inside those that matter to the subject.
- **Sources:** Project references, composition root, module contracts.
- **Relationships:** Part to responsibility, part to dependency.
- **Representation:** One logical diagram of at most twelve elements. A table with columns Part, Owns, Relies on, Source.
- **Omission check:** Every part in the diagram has a row. Name responsibilities that are split or unowned.
- **Stop when:** The key scenarios can be followed through the listed parts.

## Data

- **Question:** Who owns each kind of data, where does it live and what keeps it consistent?
- **Audience:** Engineers and architects.
- **Scope:** Data the subject creates, changes or moves.
- **Sources:** Persistence model, transactions, import and export formats.
- **Relationships:** Data to owner, store and invariant.
- **Representation:** A table with columns Data, Owner, Store, Consistency, Lost or left behind, Source.
- **Omission check:** Every stored entity the subject touches appears. State transaction boundaries and copies.
- **Stop when:** Each write in the key scenarios has an owner and a boundary.

## Deployment

- **Question:** What runs where, and what must be available for it to work?
- **Audience:** Engineers and operators.
- **Scope:** Runtime units and stores the subject uses.
- **Sources:** Orchestration, infrastructure and pipeline configuration.
- **Relationships:** Unit to node, unit to dependency.
- **Representation:** A table with columns Unit, Runs on, Needs, Difference between environments, Source.
- **Omission check:** Every runtime unit in the scenarios appears. Mark what is known only from configuration.
- **Stop when:** Each unit has a place and its dependencies.

## Qualities

- **Question:** Which security, reliability, performance and operability needs shape the design, and what shows they are met?
- **Audience:** Architects, security and operations.
- **Scope:** Needs that would change the design if they changed.
- **Sources:** Requirements, limits in code, tests, telemetry.
- **Relationships:** Quality to mechanism and to evidence.
- **Representation:** A table with columns Quality, Need, Mechanism, Evidence, Gap.
- **Omission check:** Consider security, reliability, performance and operability, and say which have no stated need. List limits nobody has measured.
- **Stop when:** All four are accounted for.

## Decisions

- **Question:** Which choices shaped the design, why, and what would reopen them?
- **Audience:** Architects and future maintainers.
- **Scope:** Choices that are costly to reverse.
- **Sources:** Decision records, work items, pull requests.
- **Relationships:** Decision to reason, alternative and superseding decision.
- **Representation:** A table with columns Decision, Reason, Alternative, Status, Reopen when, Source. Write "not recorded" where no reason is recorded.
- **Omission check:** Every decision record that affects the subject appears, including superseded ones people may still follow.
- **Stop when:** Each part of the design with a credible alternative has a row.

## Claims

- **Question:** What must be true for the stated use, who has the authority to say so and what shows that it holds?
- **Audience:** The owner deciding whether to rely on the subject.
- **Scope:** Claims whose failure would change the decision.
- **Sources:** Commitments, acceptance criteria, tests, run records.
- **Relationships:** Claim to authority, to check and to result, all three required.
- **Representation:** A table with columns Claim, Authority, Check, Result and revision, Independence and limits, Verdict. Verdict is Supported, Failed, No evidence or Unclear scope.
- **Omission check:** Every acceptance criterion that affects the use maps to a claim. Follow one check back to its authority.
- **Stop when:** Every claim has a verdict.

## Applicability

- **Question:** Do the results apply to this version, configuration and use?
- **Audience:** The owner and whoever has to repeat the checks.
- **Scope:** Every result used in Claims.
- **Sources:** Run records, revisions and their content, environment configuration.
- **Relationships:** Result to revision, environment and data.
- **Representation:** A table with columns Result, Ran on, Same content as described, Environment and data, Invalidated by.
- **Omission check:** Every result has a row. Keep an observed failure, missing evidence and uncertain scope apart.
- **Stop when:** Each result is accepted, limited or rejected with a reason.

## Discrepancies

- **Question:** Where do intent, implementation and observed behavior disagree, and what remains unknown?
- **Audience:** Whoever can resolve them.
- **Scope:** Differences that affect the reader's judgment.
- **Sources:** Everything read for the other sections.
- **Relationships:** Discrepancy to both sources and to the person with authority.
- **Representation:** A table with columns Discrepancy, Kind, Consequence, Who can resolve it, Sources. Kind is Conflict, Unmet, Undocumented, Unknown or Inaccessible.
- **Omission check:** Every conflict and gap mentioned elsewhere has a row. Include evidence you could not open.
- **Stop when:** Each has a consequence and someone who can resolve it.
