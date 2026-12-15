---
name: project-messaging
description: >-
  Sends and reads Ultra Handoff direct or channel messages through send_message, list_conversations, get_thread and search. Use for project chat updates, replies and retrieving conversation context.
---

# Project Messaging

Messages are client-visible content writes. You can send into an existing conversation id, but MCP cannot create direct conversations, delete messages or change channel membership.

## When to use

- You need to send a channel/direct update or reply in an existing thread.
- You need to read recent conversation context before answering or acting.

**Do not use for:** Milestone-specific discussions (task-comments), starting a new direct conversation (not supported) or formal change decisions.

## Scope and non-negotiable rules

- Find the conversation first: list_conversations lists direct chats with at least one message; channels are found via search. Never invent a conversationId.
- Read the thread with get_thread before replying to complex topics; use parentId equal to a root message id for threaded replies.
- Default to concise, accurate updates. Do not send duplicate updates across comment and chat.
- Message markdown ≤64,000 characters; same supported dialect. Mentions need verified user ids. Never include secret values.
- A result is sent only when it reports executed; approval_required/pending means awaiting confirmation.

## Inputs to establish

1. The conversation or thread and the audience (client/internal).
2. The facts to communicate, source records and requested action.
3. Whether a reply belongs in-thread or as a new root message.

## Workflow

1. get_agent_context; confirm write.
2. Resolve target: list_conversations then search for channels or messages if needed.
3. get_thread to read context and find root message ids for replies.
4. Draft a scannable message: what changed, why, what is needed, by when, link/reference to record.
5. send_message with conversationId, markdown, optional parentId, unique clientNonce.
6. On executed, re-read with get_thread around the new message if confirmation is needed. Report pending states accurately.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_conversations` / `search` | Find direct conversations and channels; channel not in list_conversations. |
| `get_thread` | Read timeline; before/after/around message id; max 50 per page. |
| `send_message` | conversationId, markdown, optional parentId, clientNonce. |
| `create_channel` | Create public/private channel; no participant changes or delete. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- One message per update; use comments for milestone-specific detail and messages for conversation/channel awareness.
- Do not narrate internal tool calls or commit-by-commit progress.
- Clarify assumptions and mark decisions as proposed until formally recorded.
- Client channels: no internal-only notes, estimates not yet approved or secret details.

## Validation

1. Result executed; target id and thread reply parent are correct if shown in read-back.
2. Message contains no secrets or false completion claims.
3. Pending approvals reported as such; throttled retried after delay with same nonce.

## Failure handling

- No conversation found — tell user to start the direct chat in Handoff or use a comment/channel; do not invent an id.
- Send pending approval — report and stop.
- Thread closed/not found — re-read conversation and ask if ambiguous.

## Common mistakes

| Bad | Good |
|---|---|
| Calling send_message with a made-up conversation id | Look it up first. |
| Posting update to both chat and milestone comment | Choose the right surface, reference the other. |
| Saying sent when pending | Report awaiting approval. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
