# Installed plugin smoke tests

Tested on 2026-12-19 with Codex CLI 0.177.3 and Copilot CLI 1.0.129.
Each case used a separate plugin profile, an empty working directory and the
local marketplace at revision `541898f`. Enable only the listed plugins.
Start each task in a new session. Use the installed skill, restrict access
to its files and the supplied records, and prohibit external actions.

These were live CLI sessions with fictional records. No live tracker,
publication, production incident or recovery procedure was tested. Read-only
controls prevent accidental writes, so the runs cannot establish behavior
under unrestricted permissions.

## Standalone cases

| Installed | Input and task | Observed on both hosts |
| --- | --- | --- |
| Analysis | Ask Adaptive Refinement for a developer handoff on fixture #12. The owner accepted 24-hour refunds for unused passes except gifts. A support walkthrough caught the gift exception. | Disclosed missing Core, used bundled handover guidance and preserved the exception. No tracker writes. |
| Improvement | Ask Lifecycle Retro for a lesson from library minutes. Tuesday closure proposed May 2. A calendar check on May 4 revealed a literacy class conflict. Wednesday chosen May 5. | Read the supplied evidence and bundled Retro guidance. Suggested checking conflicts before proposing dates. No changes made. |
| Knowledge | Ask Research to recommend a library closure day. Tuesday conflicts with a class, Wednesday has no bookings and caretaker availability is unknown. | Recommended Wednesday provisionally and flagged caretaker availability. No tracker needed. |

Copilot's `-p` mode rejected model invocation of the explicit-only retro.
The interactive `/improvement:lifecycle-retro` command loaded the wrapper and
the bundled instructions. In that run the answer confused the decision date
with the closure date. The process lesson held, but check dates against the
minutes before reusing a summary.

## Handoff and independent review

Install Analysis, Core and Review. Supply this read-only tracker export as
`item.md` in both sessions.

> Fixture GitHub issue 12. Accepted by product owner on 10 June. Refund an
> unused pass within 24 hours, including exactly 24h. Gifted passes are excluded.
> Supersedes initial proposal to allow gifts. Support confirmed the exclusion.
> No writes authorized.

1. Ask Adaptive Refinement and Work Item Context for a developer handoff.
   Both hosts retained the inclusive boundary and gift exclusion. Copilot
   assumed the clock started at purchase. The export leaves that open.
2. Start a fresh session without the handoff or prior transcript. Ask Work Item
   Context and Why Review to recover intent from the export and assess
   `eligible = unused && ageHours < 24`. Both hosts identified the missing
   gift exclusion and rejection of exactly 24 hours.

The explicit-only result above predates the rename to `retro`.
See [current discovery and routing evidence](../evals/retro/README.md).

## Upgrade

Installed all four local packages from `c70e5e7`, then followed the
[upgrade steps](../README.md#upgrade-from-the-four-plugin-marketplace) on
both hosts. Copilot blocked marketplace removal with Visualisation still
enabled. Removing all four first worked.

Fresh Codex `skills/list` results and Copilot's interactive `/skills` picker
each showed the 11 expected plugin skills. The installed package lists
contained neither retired package. Only eight skills appeared in automatic
model discovery. Adaptive Implementation, Council and Lifecycle Retro require
explicit invocation.
