# Technical Documentation — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Document shapes and mandatory questions

| Shape | Reader question it answers | Core sections | Usual kind |
|---|---|---|---|
| Project brief | What are we building and why? | Goal, users, scope/non-goals, constraints, success, risks | requirement |
| Setup guide | How do I get this running? | Prerequisites, config keys, steps, verification, troubleshooting | reference |
| API reference | How do I call this correctly? | Auth, base URL, resources, schemas, errors, examples, limits | reference |
| Technical spec | What behaviour is required and testable? | Context, goals/non-goals, behaviour, edge cases, acceptance, open questions | requirement |
| Architecture document | How is it structured and why? | Context/drivers, components, data flow, tradeoffs, risks, decisions | reference |
| Onboarding guide | How do I become productive here? | Access, map, first tasks, conventions, where to ask | note |
| Runbook | What do I do under pressure? | Preconditions, exact commands, checks, rollback, escalation | reference |
| Release notes | What changed and what should I do? | Version/date, highlights, breaking changes, migration, known issues | note |

## Quality bar

- Separate **Confirmed**, **Proposed** and **Unknown**. A proposal is not a contract.
- Replace adjectives with observable checks: "p95 under 300 ms for cached requests" beats "fast".
- Put the happy path first, but include failure and rollback paths for operators.
- Link to milestones for execution and decisions; a document is not proof of implementation.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
