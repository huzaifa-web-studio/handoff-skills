# Phase Management — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Phase doc example structure

- **Phase 1 — Foundation:** goal (secure development environment and validated architecture); entry (project brief approved); exit (env keys declared, architecture decision accepted, first vertical slice milestone created); milestone numbers/titles.
- Review checkpoint: what evidence is inspected before phase 2.

## Operations

- Discover existing labels: `list_milestone_facets`.
- Set label: `create_milestone.phaseNumber` or `update_milestone.phaseNumber` (null clears on update).
- Changing many labels: individual updates with `expectedUpdatedAt`; report partial completion.
- No phase archive/delete/rename entity method. A phase with no milestones simply stops appearing in facets.

## Completion semantics

Phase completion is computed by reading the milestones in that phase and verifying each is done/accepted or explicitly cancelled. Record the review outcome as a document or comment if needed; do not call an invented phase-completion tool.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
