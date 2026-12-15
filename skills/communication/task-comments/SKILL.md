---
name: task-comments
description: >-
  Writes, replies to and edits Ultra Handoff milestone comments for decisions, progress, blockers and handover. Use for milestone-specific discussion with create_comment, list_comments and update_comment.
---

# Task Comments

Milestone comments are the discussion record attached to delivery work. Root comments carry replies; comments are client visible when the milestone is. Use them for signal, not narration.

## When to use

- A milestone needs a durable comment about scope, a decision, blocker, review or handover.
- You need to read a milestone discussion or reply to a root comment.

**Do not use for:** General channel updates (project-messaging) or creating formal change requests for scope changes (decision-management).

## Scope and non-negotiable rules

- Read the existing thread with list_comments before adding a duplicate or reopening a settled point.
- Replies use create_comment with parentId equal to a root comment id. There is no separate reply tool; replies are returned within roots.
- update_comment edits only your own comments and replaces the markdown body. There is no delete.
- Do not post commit-by-commit logs. Use one comment per decision, blocker, handover or significant question.
- Markdown and mentions follow verified syntax; resolve ids and never include secrets.

## Inputs to establish

1. Project id and milestone id.
2. Existing comments and root ids from list_comments.
3. Purpose: decision, blocker, handover, question, scope clarification.
4. Evidence/link and requested action/owner.

## Workflow

1. get_agent_context; confirm write.
2. list_comments (cursor/limit) and read relevant roots/replies.
3. If scope changes, use change requests rather than burying it in a comment.
4. Draft concise structured comment: context/decision, evidence, impact, next owner/action.
5. create_comment; for reply pass root parentId; use unique clientNonce.
6. On executed, list_comments and verify; report pending states honestly.
7. To fix own comment, update_comment with original+correction merged and fresh nonce; no delete.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_comments` | Read milestone timeline; roots oldest to newest per page with replies. |
| `create_comment` | projectId,milestoneId,markdown,parentId?,clientNonce. |
| `update_comment` | Edits only own comment; whole markdown replacement. |
| `create_change_request` | Formal scope deltas instead of ordinary comment. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Decision comment: decision, why, alternatives, impact, link to doc.
- Blocker comment: what is blocked, needed from whom, default if no response, status.
- Handover comment: what changed, verification evidence, what remains, link to report.
- Questions should name a person by verified id and a needed-by date if real.

## Validation

1. Read-back shows comment/reply in correct thread.
2. No duplicate, no unverified claims, no secret value.
3. Scope change was routed to a change request where appropriate.

## Failure handling

- pending approval — report awaiting confirmation; no duplicate.
- comment not found/not own — cannot edit; add correction only if appropriate.
- stale thread — re-read before replying.

## Common mistakes

| Bad | Good |
|---|---|
| Posting every step as a comment | Post decisions, blockers and handover only. |
| Editing someone else's comment | Explain only your own can be edited. |
| Hiding a scope change in a comment | Raise a change request. |

## File changes are a separate staff-only record

Do not paste a long file list into a client-visible milestone comment. When files were changed for a milestone, the `file-change-recording` skill uses `record_milestone_file_changes` for the staff-only Files changed tab. Keep the comment focused on outcomes, evidence and remaining work; optionally say the staff file summary was recorded if the tool result was executed.

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
