---
name: mentions-and-notifications
description: >-
  Mentions real Ultra Handoff members using verified ids and reads the person's notification bell. Use when a comment or message should notify someone, when resolving who a mention refers to, or when asked what notifications exist.
---

# Mentions And Notifications

A mention is a markdown user link resolved by opaque user id, never by display name. Notifications are read-only through MCP.

## When to use

- A comment/message needs to direct someone's attention with a mention.
- You need to read the current user's notifications.

**Do not use for:** Creating members, changing notification settings or marking notifications read (tools do not exist).

## Scope and non-negotiable rules

- Resolve people with list_members or get_project/suggest_assignees; read the id, do not infer it from a name.
- Mention syntax: `@[Display Name](user:<id>)` in comments, messages and content.
- Mention only people who need the information or action; avoid mass mentions.
- list_notifications returns the granting person's own bell; there is no tool to mark read, subscribe or change preferences.
- Never expose email/contact/rate data — the API does not return it.

## Inputs to establish

1. The person's name/role or context and the target project.
2. The content and why the mention is needed.
3. Notification list with cursor/limit if reading.

## Workflow

1. Use list_members search to resolve exact user id(s); if multiple match, ask or disambiguate by visible role/skills.
2. Confirm the person can access the project/content; a mention does not grant access.
3. Draft content with mention syntax and only needed context.
4. Send via create_comment/send_message/create_document etc; result executed required.
5. For notifications, call list_notifications and summarize unread/linked items; do not claim to mark read.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_members` | Search directory; returns ids, display name, role, position, skills/availability; no emails/rates. |
| `list_notifications` | Read person's bell with cursor/limit; read-only. |
| `create_comment` / `send_message` | Carry mention syntax; confirmation may be needed. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Mention in a milestone comment when the person owns the milestone/decision; in channel messages when the whole group needs awareness, avoid singling out unnecessarily.
- A display-name change does not change id-based mentions.
- If person is not a project member, mentioning them does not give access; tell the user.

## Validation

1. Mentioned id resolved from real data and embedded in correct syntax.
2. No secret/internal content leaks to inappropriate audience.
3. Notification answer distinguishes unread/read and links; no claim of modifying them.

## Failure handling

- No matching member — report and ask; do not approximate an id.
- Ambiguous people — ask which one.
- Write pending — mention is not delivered until approved/executed.

## Common mistakes

| Bad | Good |
|---|---|
| Writing `@Sam` as plain text and expecting a notification | Use full verified mention syntax. |
| Mentioning everyone in a client channel | Mention only responsible people. |
| Saying "I marked notifications read" | State notifications are read-only via MCP. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
