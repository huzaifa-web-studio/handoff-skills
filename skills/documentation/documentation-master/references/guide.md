# Documentation Master — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Domain routing

| Need | Skill |
|---|---|
| Markdown syntax, supported blocks, mentions, env chips, uploads | document-formatting |
| Structure for guide/spec/API/architecture/onboarding/release doc | technical-documentation |
| Link/unlink docs, primary requirement | documentation-linking |
| Update long-lived docs without losing edits | documentation-maintenance |
| Audit accuracy/completeness/visibility | documentation-review |

## Verified document operations

`list_documents(projectId, search?, page?, pageSize?)`; `get_document(projectId, documentId)`; `create_document(projectId,title,markdown,kind?,visibility?,milestoneId?,clientNonce)`; `update_document(projectId,documentId,title?,markdown?,visibility?,expectedUpdatedAt?,clientNonce)`; `link_document(projectId,documentId,milestoneId,isPrimary?,clientNonce)`; `unlink_document(projectId,documentId,milestoneId,clientNonce)`. There is no delete, folder, move or document-comment tool. Markdown limit is 64,000 characters, title 200, kind 32.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
