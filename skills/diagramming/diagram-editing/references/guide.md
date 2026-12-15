# Diagram Editing — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Edit safety ladder

1. **Metadata only:** `update_diagram`.
2. **Small graph changes:** `edit_diagram` with add/update/remove arrays.
3. **Positions only:** `layout_diagram` or autoLayout.
4. **Many changes/rework:** full read, design new graph, then `set_diagram_graph` only with confirmation because omitted items are removed.

## Data semantics

- `updateNodes[].data` merges by default; nested objects merge and arrays reconcile. Use `dataMode:"replace"` for a clean object, `unsetDataKeys` for removals.
- Each edge id must be unique; source and target must resolve. Handles are top/right/bottom/left.
- A node removal cascades to its incident edges. Check whether an edge update is still needed after node removal.
- After any write, `get_diagram` returns a fresh `updatedAt`; use it for the next write.

## Limits and gaps

No graph delete tool, no export, no external import, no bulk operation across diagrams. Archive is the supported retirement path.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
