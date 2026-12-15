# Decision Management — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Change request anatomy

1. **Change:** one-sentence delta.
2. **Reason:** business/technical trigger.
3. **Impact:** scope, milestones, timeline, cost/effort assumptions, risk, testing.
4. **Proposed approach:** what work would be added/changed.
5. **Alternatives:** including not doing it.
6. **If declined:** consequence and recommended default.

## Decision record anatomy

Context → decision driver → options considered (pros/cons) → decision → consequences/risks → follow-up actions → status (proposed/accepted/rejected) → owner/date → links.

## Formal rules

- `create_change_request(projectId, milestoneId, title, markdown, clientNonce)`: markdown max 64,000.
- `update_change_request` changes an open request's title/body; `withdraw_change_request` closes it while keeping history.
- `decide_change_request(projectId, milestoneId, changeRequestId, decision, note?, clientNonce)` is a commitment. The person confirms via elicitation or Handoff approval; only a result reporting executed is a recorded decision.
- Comments and docs can communicate a decision but never substitute for the formal recorded decision.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
