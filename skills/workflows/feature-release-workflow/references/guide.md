# Feature Release Workflow — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Phase gates

1. **Scope freeze:** in-scope milestones identified; open changes resolved/held.
2. **Evidence:** test reports, checklist evidence, defect/risk status, migration/rollback rehearsal.
3. **Docs/comms:** release notes, runbook, support ownership, audience-specific notices.
4. **Go/no-go:** named decision owner; outcome go/conditional/no-go with conditions.
5. **Deploy (external):** runbook followed by authorized humans/systems.
6. **Verify:** smoke, monitoring window, rollback decision.
7. **Record/close:** deploy report with provenance, update readiness record, close milestones appropriately, schedule follow-ups (flag cleanup, docs).

## Checklist highlights

- Env prerequisites: names/restricted flags/set status from `list_environment_keys`; values never requested.
- Migrations: expand-contract and rollback/forward-fix documented; untested rollback labelled.
- Release notes: highlights, breaking changes, migration, known issues, contact/role.
- Comms: internal vs client versions; no internal hostnames/secret details.
- State: no release execution tools exist; all deploy actions are external.

## Non-goals

No artifact publishing, tagging, infrastructure checks, on-call scheduling or automated verification via MCP.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
