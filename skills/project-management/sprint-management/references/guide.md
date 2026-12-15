# Sprint Management — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Supported convention example

**Iteration:** 2026-S12, two weeks. **Labels:** version `2026-S12` on selected milestones (or a dedicated phaseNumber if version labels are reserved for releases — choose one and document it). **Record:** internal doc "Iteration 2026-S12" with goal, dates, selected milestone ids, manual capacity input/source (if any), dependencies, risks, review date. **Review:** read each milestone status/checklist/test evidence; list done vs carried over; after approval update labels of carried-over milestones.

## Metrics that are honest

- Count of completely done milestones in the iteration (scope: listed ids, date checked).
- Estimate sum for completed vs selected milestones (minutes, from milestone fields) — labelled estimate coverage, not velocity.
- Tracked actual seconds from time tools for the period — label billable/visibility limits.
- Blocked count and unowned dependencies.

Do not compute velocity, burndown or carry-over percentage as if the product stores sprint scope snapshots; any such calculation needs manually saved start/end data and must be described as manual.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
