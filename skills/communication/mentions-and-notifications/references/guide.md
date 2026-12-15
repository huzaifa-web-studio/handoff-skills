# Mentions And Notifications — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Resolving a mention

1. Call `list_members` with search term.
2. Confirm exactly one plausible person; use project membership when relevant.
3. Use their id in `@[Display Name](user:id)`.
4. Send content through the intended surface and verify executed.

A mention does not bypass permissions: if the person cannot access the project/document, they still cannot see it. Do not fetch or infer emails, phone numbers or rates; the API does not expose them.

## Notifications

`list_notifications(cursor?, limit?)` returns the current person's bell entries with what happened, where it links and unread state. It is read-only from MCP. For "mark all read" or subscription changes, direct the person to the Handoff UI. Paging uses cursor; do not repeat pages.

## Group addressing

- Milestone comment: mention the owner/reviewer who must act on that milestone.
- Channel message: use `@[Name](user:id)` for the specific decision-maker; channel members already receive the message.
- No `@channel`/`@here` special syntax is documented; do not invent broadcast tokens.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
