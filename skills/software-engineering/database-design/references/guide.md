# Database Design — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Design method

1. **Invariants:** what must always be true (unique email per workspace, order total ≥ 0).
2. **Access patterns:** top reads/writes, volume, ordering, tenancy boundaries.
3. **Entities and keys:** ID strategy, tenant columns, timestamps.
4. **Relationships:** 1:1, 1:N, N:M via join table; FK actions.
5. **Constraints/indexes:** unique, check, not-null, FK; composite indexes matched to queries.
6. **Concurrency/lifecycle:** optimistic concurrency, state transitions, soft delete/retention.
7. **Migration:** expand schema → dual-write/backfill → verify → switch reads → contract. Rollback at each step.

## ERD authoring

Call `get_diagram_catalog` and `get_diagram_template` for `erd`; use entity shapes with fields `{name,type,key}` where supported and edge cardinality labels (`1:N`). Discover exact shapes; do not invent. Link the diagram/spec to milestones via `link_document`; diagrams have no document-link tool, reference by title/id in the spec.

## Limits

No DB connection, SQL runner, migration executor, data sampling or query plan tool exists in MCP. The migration checklist records external execution and evidence.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
