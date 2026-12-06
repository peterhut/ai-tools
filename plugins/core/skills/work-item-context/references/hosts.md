# Host compatibility

The skill is instructions and Markdown references; authenticated tracker operations come from the host. A tool's absence is not evidence that the tracker has no work item or that the caller has no permission.

## Codex and GitHub Copilot CLI

The Core plugin uses the repository's native manifests and the same skill directory on both hosts. Automatic skill discovery is enabled: adaptive implementation can reach this shared capability, and users can invoke it explicitly. Discover an installed `work-item-context` skill by name using the host's normal skill mechanism; do not assume installed plugins are filesystem siblings. If missing, disclose the gap and preserve the caller's standalone workflow. The consumer does not copy the skill or install it automatically.

## Microsoft 365 Copilot

Microsoft documents [personal Copilot Chat skills](https://learn.microsoft.com/en-us/plugins/build-copilot-chat-skills) uploaded as SKILL.md or a ZIP with SKILL.md at its root and references beneath it. For this skill include its references and configuration template. The repository's Codex/Copilot CLI plugin manifests are not M365 app manifests.

Chat skills require the documented license and tenant support (currently Premium; Information Barriers restrictions apply). [Declarative agents](https://learn.microsoft.com/en-us/plugins/declarative-agent-skills) have their own authoring routes and package limits. Verify the intended route instead of treating all Copilot products as the same host.

Skill scripts cannot make authenticated network calls. Use enabled connectors, API actions, MCP, or other external capabilities invoked by the orchestrator. Without tracker tools, work from supplied evidence, disclose freshness/access gaps, and offer proposed updates. Local repository files such as AGENTS.md may also be unavailable; provide the relevant configuration explicitly. Do not assume CLI commands or adaptive implementation's coding/delegation facilities are available in M365.

These are documented compatibility paths, not live tenant validation. Verify discovery, relative reference loading, tool access, read-only behavior, and authorized writes in each intended host before claiming operational support. Sources checked 2026-12-05; recheck current host restrictions when packaging for M365.
