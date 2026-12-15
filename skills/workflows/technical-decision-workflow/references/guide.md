# Technical Decision Workflow — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Decision record format

- Title: decision in verb/noun form ("Use queue retries with provider idempotency keys").
- Status/date/owner: proposed/accepted/superseded.
- Context and drivers: constraints that matter.
- Options: description, pros, cons, evidence/confidence.
- Decision and rationale: what we choose and why now.
- Consequences: positive, negative, follow-up, reversibility.
- Follow-ups: milestone/checklist/doc links and owners.

## Workflow integration

1. **Analysis only:** chat or draft doc marked proposed.
2. **Technical decision within scope:** decision doc accepted by authorized owner; create/link follow-up milestones.
3. **Decision changes client scope/time/deliverables:** create a change request, wait for the formal decision tool to report executed through the person, then update scope/docs.
4. **Superseding:** new dated record; link/reference old one; don't rewrite history silently.

No ADR object/status field exists; doc status is text. MCP cannot enforce future adherence. No meeting scheduling or voting tools.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
