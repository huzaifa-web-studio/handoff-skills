# Dependency Management — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Dependency record fields

- **Dependent milestone:** id/title.
- **Prerequisite:** milestone id or named external item.
- **Condition:** observable completion/decision/access needed.
- **Owner:** accountable person/role if known.
- **Evidence checked:** status/doc/decision read.
- **Impact if late:** what cannot start/finish.
- **Fallback/default:** what happens if not resolved by a date.
- **Type:** finish-to-start, decision, access/environment, content/design, external vendor.

## Critical path without a graph tool

Read all in-scope milestones. List the longest chain of dependent milestones by phase/dates/conditions. Focus attention on the chain and on any prerequisite with no owner or no evidence. Present this as an analysis based on the written dependencies, not a computed product feature.

## Writing dependencies

Add a `## Dependencies` section to each dependent milestone description. Example: "Requires `mil_api` (API contract v2 accepted, see decision record) before UI integration starts." Because update_milestone replaces description, read and merge the whole body. Use comments or a project doc for cross-project maps. A blocked milestone uses status `blocked` with a `statusNote` naming prerequisite and unblock owner.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
