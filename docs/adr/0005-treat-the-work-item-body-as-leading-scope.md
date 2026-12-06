# Treat the work item body as leading scope

For work item context, the issue body is the leading account of scope. For Azure DevOps PBIs, Description and Acceptance Criteria jointly serve this role; neither silently overrides the other. Conflicting comments or other accounts trigger a question to the user rather than an agent choosing which account supersedes the other. Recency, assignment, or authorship alone does not resolve a conflict. This keeps scope discoverable in a stable place while requiring explicit reconciliation when discussion and the body diverge. Parent Features provide context; conflicting parent requirements require clarification rather than silently expanding the PBI.

Accepted during the design interview for [issue #30](https://github.com/peterhut/ai-tools/issues/30). The user explicitly chose body precedence over allowing a later accepted comment to silently supersede it.

The user retains judgment over disclosed conflicts. When the agent identifies a conflict and proposes a resolution, the user may direct work to proceed despite it. Record that explicit choice and any stated rationale under the existing write authorization. This is a human resolution of the conflict, not permission for the agent to infer approval from a comment or state change.

A later session honors that recorded exception when it clearly applies to the current situation. Changed circumstances or unclear scope require clarification; the existence of an exception does not authorize unrelated departures. The leading scope description may also designate a versioned linked specification as authoritative detail while retaining the outcome, scope summary, and acceptance criteria. An arbitrary link in a comment cannot establish that authority.
