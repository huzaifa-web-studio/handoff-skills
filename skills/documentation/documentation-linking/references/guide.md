# Documentation Linking — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Semantics

- A milestone can reference multiple documents. `isPrimary` marks a shared requirement as its primary requirements.
- The link is stored on the milestone relationship, so the document stays intact if unlinked.
- There is no tool to reorder links, delete a doc, add document-to-document edges or create milestone-to-milestone structured dependencies.
- To discover current links, read `get_milestone`; to inspect docs, use `list_documents` then `get_document`.

## Link plan

| Milestone | Document | Role | Visibility check | Action |
|---|---|---|---|---|
| mil_x | doc_spec | primary requirement | shared and client-safe | link isPrimary true |
| mil_x | doc_test | verification report | internal acceptable | link |

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
