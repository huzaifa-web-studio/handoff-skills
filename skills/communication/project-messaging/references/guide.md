# Project Messaging — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Surface choice

| Need | Surface |
|---|---|
| Update the people following a project/channel | `send_message` to channel conversation id |
| Discuss one milestone's scope, decision or handover | `create_comment` via task-comments |
| Reply inside an existing message thread | `send_message` with `parentId` root id |
| Start a new direct conversation | Not supported by MCP; person starts it in app |

Channels are found with `search`, not `list_conversations`. `create_channel` supports title, description, visibility public/private (default private), memberIds and identity fields; there is no add/remove member tool. Message results should be described as executed/pending, never as guaranteed read by recipients.

## Message shape

1. Lead with the outcome/ask in the first line.
2. Add two or three supporting facts or a link.
3. State the decision/owner needed.
4. Mention a person only with a real `@[Name](user:<id>)` mention when action is needed.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
