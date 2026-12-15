---
name: decision-management
description: >-
  Records technical and scope decisions, raises and updates formal Ultra Handoff change requests, and transmits confirmed outcomes. Use when a choice changes scope, cost, milestones or architecture, or when a decision must be documented and acted on.
---

# Decision Management

Two artifacts matter: decision records for choices, and formal change requests for scope deltas. The model may draft and raise a request, but must never claim acceptance unless the actual decision tool result reports executed.

## When to use

- A scope addition/change emerges during delivery.
- A technical/process decision needs a durable record and follow-up work.
- A change request must be created, updated, withdrawn or its outcome communicated.

**Do not use for:** Making the approval decision on the client's behalf (only the commitment tool with person confirmation does that under policy), or ordinary status updates.

## Scope and non-negotiable rules

- Formal scope change: create_change_request with clear delta, reason, impact on milestones/time/quality, proposed approach, consequence if declined. Do not silently absorb it into an in-progress milestone.
- Only decide_change_request records a formal decision and it requires the person's confirmation flow. Never call it on the person's behalf just because they said "yes" in chat; explain the approval step.
- Withdrawing keeps history. Updates replace title/body only on open requests.
- Decision record in a document should include context, options, decision, rationale, consequences, status (proposed/accepted) and owner/date.
- No structured dependency/impact engine exists; state assumptions explicitly.

## Inputs to establish

1. Project and milestone ids.
2. Current scope and evidence from get_milestone, linked docs, existing change requests.
3. What changed, why now, alternatives, impact and proposed handling.

## Workflow

1. Read milestone scope, checklist, linked requirements and list_change_requests to avoid duplicates.
2. Classify: within-scope clarification vs out-of-scope change. If formal, draft CR.
3. Call get_agent_context; create_change_request with markdown and nonce. Result may be executed or pending approval.
4. Do not edit milestone scope to match the change until the CR is actually accepted; wait for person to use the commitment flow.
5. After accepted result is known, update affected scope/docs with fresh reads and link the change in comments.
6. For technical decisions, create a decision record document and link/communicate; mark proposed until authorized.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_change_requests` / `get_change_request` | See open/closed history and whether edit/withdraw is allowed. |
| `create_change_request` / `update_change_request` / `withdraw_change_request` | Draft/revise/pull back with nonce; formal content. |
| `decide_change_request` | Formal accept/decline; commitment confirmation; never self-approve. |
| `create_document` / `create_comment` | Decision record and communication. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Within-scope ambiguity: clarify in comment/doc, no CR. New deliverable, material estimate/time change, changed acceptance, or new external dependency: CR.
- Rejected CR: do not implement; record rationale and alternatives. Withdrawn CR: history remains.
- Use a decision record for architecture/tooling choices that do not change client scope; use both when they do.

## Validation

1. CR has all six parts: what changed, why, impact, proposed approach, alternatives, consequence if declined.
2. No milestone scope or status changed to reflect an unapproved change.
3. Decision doc clearly labels proposed vs accepted and links evidence/approver.

## Failure handling

- approval pending — CR not yet submitted/accepted; report exact state.
- decision not executed — do not update scope; remind that the person must confirm.
- stale CR — read current state; only open requests editable/withdrawable.

## Common mistakes

| Bad | Good |
|---|---|
| Taking a casual "sure" as formal approval | Explain the confirmation flow or wait for actual recorded decision. |
| Updating milestone scope while CR is open | Leave scope unchanged until decision. |
| Recording a decision without alternatives/impact | Use the decision template. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
