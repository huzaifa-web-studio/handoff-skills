---
name: project-communication
description: >-
  Plans and delivers clear Ultra Handoff project communication across comments, messages, documents and milestones: status updates, stakeholder cadence, client vs internal visibility, decisions and escalations. Use when deciding what to communicate, to whom, where and when.
---

# Project Communication

Every message costs the reader attention. The skill chooses the right surface and audience and communicates evidence, impact and asks without narrating tool activity.

## When to use

- A status update, stakeholder message or handover summary must be written.
- Communication is scattered, duplicated or leaking internal detail to clients.

**Do not use for:** Wording-only message composition (project-messaging) or formal decision capture (decision-management).

## Scope and non-negotiable rules

- Read current records before reporting status; never invent progress, approvals or ETAs.
- Choose one primary surface: milestone comment for work-specific detail, channel/direct message for audience awareness, document for durable reference. Do not duplicate the same update everywhere.
- Respect audience: shared docs and client channels are client visible. Strip internal estimates, risks or security notes not approved for sharing.
- Lead with the ask/outcome, then evidence, then next step/owner. State uncertainty explicitly.
- Formal scope changes go through change requests, not casual chat.

## Inputs to establish

1. Audience and what they need to decide/know.
2. Verified status from board, milestones, linked docs/comments and time.
3. Visibility boundary and any approval needed.
4. Cadence or trigger (milestone transition, blocker, weekly).

## Workflow

1. Gather facts with read tools; note evidence and gaps.
2. Choose surface and audience using references/guide.md.
3. Draft concise message with outcome, evidence, ask, owner/date.
4. Send via matching specialist tool after preflight; check visibility and confirmation.
5. Verify executed result and record any durable decision/document link.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_milestone_board` / `get_milestone` | Facts for status communication. |
| `create_comment` / `send_message` | Deliver milestone-specific chat; pending approvals are not delivered. |
| `create_document` / `update_document` | Durable reports for larger audiences. |
| `create_change_request` | Formal scope communication. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Weekly client update: outcomes delivered, in progress, decisions needed, next milestones, risks. No raw commit list.
- Milestone handover: what changed, evidence, unresolved.
- Escalation: blocker, impact, decision needed, who, deadline, default action.
- Internal vs client versions of same status must not leak restricted facts.

## Validation

1. Every claim traces to a read record or is labelled unverified.
2. Audience sees only intended content.
3. One clear action/owner if action needed.
4. Message delivered only if result executed.

## Failure handling

- Write pending — report awaiting approval; do not cross-post.
- Read shows stale facts — update message before send.
- Sensitive content accidentally drafted for client — stop and redact before sending.

## Common mistakes

| Bad | Good |
|---|---|
| Posting same update to comment, channel and doc | Pick primary surface and link others. |
| Client update full of internal failure detail | Client-safe outcomes/risks and next step. |
| ETA stated as commitment without evidence | Label estimate/assumption. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
