# Project Status Reporting — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Report structure

1. **Snapshot:** project, scope/filters, date/time, data sources.
2. **Outcome status:** RAG only with stated rule, or plain summary.
3. **Delivered:** milestones with status done and evidence.
4. **In progress / awaiting review:** status, checklist evidence, expected next action.
5. **Blocked / at risk:** blocker, impact, unblock owner, since/needed by, fallback.
6. **Not started / next:** ordered next milestones and dependencies.
7. **Open changes/decisions:** from change request reads if checked.
8. **Time (optional):** tracked vs estimate for stated range, note role/visibility caveat and that it is actuals.
9. **Gaps/unknowns:** what wasn't read/verified.

## Evidence rules

- Board totals can be capped in cards but report exact column totals/capped flags; use list_milestones with filters when exact ids are needed.
- Use `status` values literally. `ready` means verified/waiting, not accepted; `done` should have evidence.
- Checklist item counts require get_milestone per milestone; do not infer from descriptions in list rows.
- Dates in reports should be unambiguous and use the actual source values.
- Client versions omit internal-only docs, estimates/risks not approved for sharing and restricted time splits.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
