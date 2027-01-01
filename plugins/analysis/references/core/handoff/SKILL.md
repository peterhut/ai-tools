---
name: handoff
description: Prepare a concise handoff for a fresh session to resume work in chat, a shared local file or a work-item checkpoint.
disable-model-invocation: true
---

# Handoff

Start with what the recipient needs to do next. Use the requested focus and their access to decide what to carry forward. A handoff transfers context. It grants no new authority to implement, publish or change ownership.

Give enough context to continue without this conversation. Follow evidence tied to the requested task. Leave nearby issues and working-tree changes out unless they affect the next action. Check that a local decision applies to the governing item before presenting it as agreed scope.

- Link the governing scope and acceptance criteria. Separate agreed decisions and their reasons from proposals, unresolved questions and blockers. Identify who can resolve them and what can proceed meanwhile.
- Locate the current work. Check the relevant revision and distinguish committed changes from local edits and untracked files. Say where an unpublished patch is available or what still needs transferring.
- Say what was verified, on which version, and what failed or remains unchecked. Point to existing evidence by stable path or URL. Summarize essential facts when the recipient cannot open a source.
- Give a concrete first step, any prerequisite and the expected result. Suggest a relevant skill only if it helps the recipient.

Omit transcript history and duplicate copies of specs, logs and diffs. Remove credentials, private personal details and sensitive link parameters from every destination, including filenames and examples.

## Deliver where requested

Honor the requested destination and existing permissions. Reuse an adequate record. Without a governing item, continue from the conversation and available artifacts. No tracker setup is needed.

- **Conversation.** Return a self-contained, copyable message. Use this by default when no other destination is specified by the user or workflow.
- **Local file.** Write only to an authorized location the recipient can access. Check for existing content, preserve unrelated work, verify the saved text and return its path. A temporary file on this machine may be unreachable from another session.
- **Work item.** Use Core’s installed `work-item-context` skill to refresh governing evidence and checkpoint under its scoped write and coordination rules. Verify the update and link it. Permission to comment covers neither scope edits nor state changes.

If the requested destination is inaccessible, write permission is missing or the context skill is unavailable for a tracker update, give copyable text in chat. Identify the intended destination and what remains unsaved or unpublished. Report uncertain writes as unconfirmed and check before retrying.
