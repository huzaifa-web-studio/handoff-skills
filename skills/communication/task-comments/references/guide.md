# Task Comments — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Comment types

| Type | Must contain | Avoid |
|---|---|---|
| Decision | Decision, rationale, alternatives, consequences, link | Re-litigating already settled thread |
| Blocked | Blocker, who can unblock, needed by, fallback, status | Vague "waiting" |
| Question | One clearly owned question and impact | Multiple unrelated asks |
| Handover | Changes, evidence, remaining work, links | "Done" without proof |
| Correction | What was wrong and corrected text | Pretending history never happened |

Replies attach to a root comment id. Comment markdown uses the same converter but shorter headings profile; keep headings minimal. Comments are client-visible when seen by clients. No delete; edit only your own.

## Handover skeleton

- Changed: one or two lines.
- Evidence: commands/checks observed or explicit not-verified.
- Remaining: blockers/follow-ups.
- Link: report doc/milestone.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
