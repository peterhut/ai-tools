# Bundle upstream retrospective skills as references

Superseded by [ADR 0009](0009-own-retrospective-guidance.md).

The Codex and Copilot marketplaces expose one explicitly invoked `lifecycle-retro` skill. APM pins and packs Matt Pocock's retro and writing-for-agents together at build time. We ship their unmodified files and MIT notices as references outside the hosts' skill directories. Publishing the APM bundle directly would also register the upstream skills. Keeping them as references lets one wrapper use the same analysis categories on both hosts and produce one result with the agreed evidence and authorization boundaries. [Issue #19](https://github.com/peterhut/ai-tools/issues/19)

## Considered options

- **Adapt Matt Pocock's retro.** A fork would give us direct control over its instructions and leave us maintaining the categories. The wrapper reuses the upstream categories and requires evidence from the reviewed work before proposing a change. For example, an absent check alone is insufficient. [Pinned upstream retro](https://github.com/mattpocock/skills/blob/adadb05629fd2a12717e1db6b4aa698116b6c3c9/skills/engineering/retro/SKILL.md)
- **Adopt a broader retrospective workflow.** Netresearch's retro includes transcript processing, cross-session modes and a completion gate. This skill can work from supplied evidence and ordinary host tools, including when a transcript is unavailable. HumanLayer's published `improve-claude-md` addresses editing an instruction file after it has been selected. The separate `/retro` command cited in the issue could not be verified in the public sources checked. [Netresearch retro](https://github.com/netresearch/retro-skill/blob/be3707413bcab5267c31b82955f64fc3c829434c/skills/retro/SKILL.md) · [HumanLayer improve-claude-md](https://github.com/humanlayer/skills/blob/4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329/plugins/improve-claude-md/skills/improve-claude-md/SKILL.md)

Consumer installations use the native marketplace. Maintainers update the pins together and verify the resulting files and both hosts. [Dependency update instructions](../adaptive-implementation/dependencies.md)
