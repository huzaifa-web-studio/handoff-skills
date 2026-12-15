# Requirements Engineering — Detailed Guide

## 1. Requirement taxonomy

Use a stable, short identifier scheme in the requirement document:

| Prefix | Meaning | Example |
|---|---|---|
| `FR-n` | Functional requirement — behaviour the system must perform | `FR-3`: Customer receives an email confirmation after booking |
| `NFR-n` | Non-functional requirement — measurable quality attribute | `NFR-1`: p95 booking creation < 800 ms at 50 concurrent users on staging |
| `CON-n` | Constraint — fixed boundary (budget, stack, legal, deadline) | `CON-1`: Payments handled by hosted checkout; no card data stored |
| `OOS-n` | Out of scope — explicitly excluded | `OOS-1`: Multi-location support in MVP |
| `ASM-n` | Assumption — treated as true for planning but unconfirmed | `ASM-1`: One timezone per shop |
| `OQ-n` | Open question — unresolved, may change scope | `OQ-1`: Owner login method? |

Rules:
- Write requirements in outcome language, not implementation steps, unless the user made the implementation a constraint (`CON-n`).
- Give each requirement one source: user statement, brief section, existing document id, or `assumed`.
- Do not present assumptions as facts. If a requirement is inferred, mark it `(assumed — confirm)`.
- NFRs need a metric, a condition and a verification method. "Secure" is not an NFR; "Session cookies are HttpOnly, Secure and SameSite=Lax; verified with security checklist" is.

## 2. Asking good clarifying questions

Ask only questions where different answers change the milestone plan or acceptance criteria. A practical cap is five. Typical high-value questions:
1. Who is the primary user and what must they accomplish?
2. What already exists that we must reuse or not break?
3. What are the must-haves for the first useful release?
4. Are there hard constraints (stack, deadline, budget, compliance)?
5. Who confirms completion and with what evidence?

If the user says "I don't know", record an assumption with a default and a consequence, or an open question with an owner. Do not block on low-impact details.

## 3. Writing observable acceptance criteria

An acceptance criterion is good when a reviewer could check it without asking what it meant. Prefer Given/When/Then or a direct observable statement.

Weak → strong examples:
- "Booking works" → "Given an open slot, when a customer submits a valid booking, then the slot disappears from availability and appears on the owner day view for that date."
- "Fast" → "A valid booking request completes in under 2 seconds on staging with 50 seeded slots."
- "Secure" → "Unauthenticated requests to `/api/bookings` return 401; verified by curl evidence in the test report."
- "Mobile friendly" → "Booking form is usable at 360 px width without horizontal scrolling; verified by screenshot attachment."

Where checkboxes belong:
- **Milestones only:** `- [ ]` lines in the milestone `description` are parsed as tracked checklist items. `get_milestone` returns each item with an `itemId`; `toggle_checklist` changes `checked`.
- **Not tracked elsewhere:** documents, comments, scope entries, briefs and reports should use tables or plain bullets, never `- [ ]`, because no tool will track them.
- Keep each milestone to roughly 3–7 criteria. If you have 15, the milestone is too large or some criteria are tasks rather than acceptance outcomes.
- Never tick items in requirements work. Ticking requires observed evidence during verification; only acknowledge criteria that already have evidence recorded in a linked test report.

## 4. Milestone description update mechanics

`update_milestone.description` replaces the **entire** body. A safe update sequence:
1. `get_milestone { projectId, milestoneId }` → keep full plain text body, existing checklist lines, `updatedAt`, and lock state.
2. Compose the new markdown with all existing content plus your changes. Preserve the exact `- [ ]` text and ordering for untouched items so item identity stays intuitive.
3. Call `update_milestone` with `description`, `expectedUpdatedAt`, a new `clientNonce`.
4. `get_milestone` again and compare checklist items.

If the milestone is locked, expect rejection or approval; do not bypass by creating parallel scope entries that silently change the agreement. Scope entries (`create_scope_entry` / `update_scope_entry`) are named, client-visible markdown sections on a milestone; they support title/body updates but not deletion. Use them when the project convention stores scope deltas there, but new work during active delivery should normally be a change request or a new milestone.

## 5. Scope change discipline

Raise a change request when the request changes what was already agreed, especially if:
- a milestone is locked, in review, ready or done;
- acceptance criteria would need to be added/removed to call the milestone complete;
- timeline, cost or other milestones are affected.

`create_change_request { projectId, milestoneId, title, markdown }` creates a formal open ask. Write: what changed, why, exact impact on scope/time/milestones, proposed approach, what happens if declined. List existing ones with `list_change_requests` first to avoid duplicates.

No agent should self-approve. `decide_change_request` is a formal decision requiring `approve` scope and the person's confirmation; only call it when explicitly instructed, and only treat it as recorded when the result says `executed`. `withdraw_change_request` exists for pulling back an open request with a note; `update_change_request` edits an open request. There is no delete.

## 6. Linking and visibility

- `link_document { projectId, documentId, milestoneId, isPrimary? }` links a document to a milestone. Use `isPrimary: true` only for a **shared** requirement document that is the milestone's primary requirements; otherwise false/omit.
- `unlink_document` removes the link; the document stays.
- `create_document` visibility defaults to `internal`. Use `shared` when the client should read the brief/requirements; keep working notes, internal estimates and unresolved political items internal.
- A client cannot read internal documents (`get_document` refuses them for a client), so do not rely on an internal doc as the client-facing agreement.
- Visibility changes use `update_document { visibility, expectedUpdatedAt }`, but review the body first: once shared, everything in the document is client-visible.

## 7. Ownership, dates and phases

- Use `suggest_assignees { projectId, skills?, text? }` to get ranked user ids and reasons; fall back to `list_members`. Never invent user ids from names.
- `list_milestone_facets` returns existing phase numbers, version labels and tag ids. Reuse existing labels; do not invent a new version per milestone.
- Dates: `startDate` and `dueDate` are `YYYY-MM-DD`. Do not invent due dates the user did not give; propose them and mark as proposed.
- Milestone statuses: `todo`, `in_development`, `in_testing`, `ready`, `in_review`, `blocked`, `cancelled`, `done`. `blocked` requires `statusNote` (max 500 chars). Setting `blocked` because a requirement answer is missing is appropriate; include the exact question and owner.
- There is no task entity, sprint entity or dependency graph. Put finite steps in the checklist or scope sections, and express dependencies in prose in the description.

## 8. Verification checklist for the agent

After writing requirements:
1. Does every requirement have an id and a source or explicit `assumed` label?
2. Is every NFR measurable with a verification method?
3. Are out-of-scope items explicitly listed?
4. Are open questions listed with what they block?
5. Does the milestone description contain 3–7 observable `- [ ]` criteria and no lost prior criteria?
6. Is the shared/internal visibility correct for every written record?
7. Did you read back every modified document and milestone? Did you avoid claiming any approval or acceptance?
