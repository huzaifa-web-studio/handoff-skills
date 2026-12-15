# Project Communication — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Surface and cadence

| Communication | Primary surface | Cadence/trigger | Contains |
|---|---|---|---|
| Weekly client update | channel message or shared doc | agreed weekly/phase boundary | outcomes, next, decisions needed, risks |
| Milestone handover | milestone comment | transition to ready/done | change, evidence, remaining |
| Blocker escalation | milestone comment + channel if needed | immediately | blocker, impact, decision owner, date, default |
| Decision record | document (shared or internal) + comment link | when decided | context, decision, alternatives, consequences |
| Release notice | channel/docs | release | versions, changes, migration, known issues |
| Internal coordination | channel/direct | as needed | working detail |

## Writing rules

- Subject/outcome first: "Checkout is ready for review except refunds."
- Evidence next: test report link, specific milestone count, observed result.
- Ask/next: one owner, one date/trigger, no vague "let's sync".
- Mark assumptions and unverified claims. Do not claim client approval unless recorded in the tool result.
- Prefer bullets and short paragraphs. No wall of text.

## Escalation template

**Blocker:** … **Impact:** … **Needed:** decision from @[Name](user:id) by … **Default if no reply:** … **Record:** milestone link.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
