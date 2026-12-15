# Documentation Maintenance — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Safe update algorithm

1. Save current body and metadata from `get_document`.
2. Mark sections: unchanged, modified, removed, added.
3. Ask about any removed material that contains commitments, decisions or identifiers.
4. Build the complete new markdown.
5. Call `update_document` with `expectedUpdatedAt`.
6. Read back; if the server reports a newer version, return to step 1.

## Common maintenance triggers

| Trigger | Action |
|---|---|
| Decision changed | Update decision section and link the decision record/milestone |
| Command renamed | Update all occurrences and troubleshooting references |
| Setup drift | Re-verify steps externally before claiming tested |
| Doc too long | Split into linked docs and update links |
| Doc no longer relevant | Update title/status and unlink from active milestones; deletion is unavailable |

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
