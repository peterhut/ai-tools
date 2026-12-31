---
name: high-level-design
description: Generate a high-level design (HLD) document of an existing system or agreed proposal, with responsibilities, runtime scenarios, decisions and risks an engineer can trace to their sources. Use to document a design, not to work out a new one.
---

# High-level design

For engineers and architects who review the existing design. Explain how the parts work together and why, at the level where a different choice would have consequences. For levels, perspectives and where to look, use the [architecture dimensions](../../references/visualisation/architecture-views/dimensions.md) and [discovery guide](../../references/visualisation/architecture-views/discovery.md). Give each diagram one perspective and use the same name for an element everywhere.

Show the parts in a diagram and the main scenario in a sequence diagram. Use a table for actors, parts or scenarios when readers compare the same few facts about each. From data ownership on, write short prose or lists about what matters and why. For each decision, name the credible alternative when there is one.

Read the [stakeholder views guide](../../references/stakeholder-views/guide.md) first. It covers scope, evidence, omissions and delivery. Then write these sections:

| Section | Viewpoint |
| --- | --- |
| Context | [Context](../../references/stakeholder-views/viewpoints.md#context) |
| Responsibilities | [Responsibilities](../../references/stakeholder-views/viewpoints.md#responsibilities) |
| Key runtime scenarios | [Scenarios](../../references/stakeholder-views/viewpoints.md#scenarios) |
| Data ownership | [Data](../../references/stakeholder-views/viewpoints.md#data) |
| Integrations | [Interfaces](../../references/stakeholder-views/viewpoints.md#interfaces) |
| Deployment | [Deployment](../../references/stakeholder-views/viewpoints.md#deployment) |
| Quality attributes | [Qualities](../../references/stakeholder-views/viewpoints.md#qualities) |
| Decisions | [Decisions](../../references/stakeholder-views/viewpoints.md#decisions) |
| Risks and discrepancies | [Discrepancies](../../references/stakeholder-views/viewpoints.md#discrepancies) |
| Sources | The numbered source list |
