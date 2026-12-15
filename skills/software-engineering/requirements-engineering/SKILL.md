---
name: requirements-engineering
description: >-
  Capture and refine functional and non-functional requirements in Ultra Handoff
  as a requirement document, explicit assumptions, open questions and observable
  acceptance criteria stored as tracked milestone checklist items. Use when
  someone asks to scope a feature, write user stories or acceptance criteria,
  clarify a brief, record assumptions, or turn a client request into agreed
  delivery requirements in Handoff.
---

# Requirements Engineering

Requirements work in Ultra Handoff turns a request into records an engineer can build against and a client can accept: what the system must do, what it must not do, what is assumed, what is still unknown, and how completion will be observed.

## When to use / do not use

Use when:
- A brief or request needs functional requirements, non-functional requirements, constraints and out-of-scope boundaries.
- Acceptance criteria must be written as observable outcomes and tied to milestones.
- Assumptions, ambiguities and open questions need recording before or during delivery.
- A vague idea needs a handful of clarifying questions and a structured requirement document.

Do not use:
- For system topology, technology choices or quality-attribute strategy: use `software-architecture`.
- For endpoint contracts or schema design: use `api-design` or `database-design`.
- To adopt new scope into an in-flight or locked milestone without a formal change: use `create_change_request` and wait for a recorded decision.
- To approve scope or sign off delivery: there is no approval tool; only milestone status flows and formal change-request decisions exist.

## Scope and non-negotiable rules

- Never invent client requirements, priorities, budgets, deadlines or approvals. Anything not stated by the user or found in project records is an **assumption** or **open question**, labelled as such.
- Only `- [ ]` checklist lines inside a **milestone description** are tracked. Documents, comments and briefs may show criteria as tables or plain lists, but only milestone descriptions create tickable items (`toggle_checklist`).
- Acceptance criteria must be observable and testable. "Works well" is not a criterion; "Booking confirmation appears within 2s and appears on the owner day view" is.
- Ultra Handoff MCP cannot run tests, read code, inspect repositories, approve requirements or deploy. Writing an acceptance criterion never proves it is met.
- Shared documents and scope entries are client-visible. Keep internal notes, estimates, risk commentary and negotiation positions `internal`.
- Never write secret values anywhere. Use `$KEY` chips for configuration references.
- No delete tool exists. Correct a document with `update_document` (whole-body replacement) and pass `expectedUpdatedAt`; correct milestones with a full replacement description that preserves checklist lines unless intentionally changing them.
- A write is complete only when the result reports `executed`; `approval_required`/`pending` must be surfaced to the person.

## Inputs to establish

1. `get_agent_context` — scopes and approval mode. If `write` is absent, draft in chat only.
2. `list_projects` → `get_project` — project identity, links, capabilities.
3. Existing context: `list_documents` / `get_document` (brief, spec, previous requirements), `list_milestones` / `get_milestone` (current scope, checklists, lock state, `updatedAt`), `list_comments` for recent decisions, `list_change_requests` for pending scope changes.
4. From the user: the outcome they want, primary users, must-have vs nice-to-have, hard constraints, what already exists, and who accepts completion. Ask at most the questions that change scope; record the rest as open questions.
5. For any rewrite, the fresh body and `updatedAt` of the target record.

## Workflow

1. **Preflight and read.** Call `get_agent_context`, resolve the project, read the brief, existing requirements, milestones, comments and open change requests. Reuse existing documents instead of creating near-duplicates.
2. **Separate facts from gaps.** List confirmed requirements with sources (user words, brief), then assumptions, then open questions that block scope or acceptance. Do not fill gaps silently.
3. **Write or update the requirement document.** `create_document` with `kind: "requirement"`, a clear title ≤200 chars and markdown ≤64,000 chars containing: goal, users, functional requirements (`FR-1`…), non-functional requirements (`NFR-1`… with measurable targets), constraints, out of scope, assumptions, open questions, acceptance summary. Choose `visibility: "shared"` for client-facing requirements; `internal` for working notes.
4. **Put testable criteria on milestones.** If a milestone already covers the work, `get_milestone` first and update its `description` via `update_milestone` with `expectedUpdatedAt`, preserving all existing `- [ ]` lines and adding 3–7 observable criteria under `## Acceptance criteria`. If a new outcome-sized milestone is needed, show the proposed milestone and checklist to the user before `create_milestone`.
5. **Link the requirement document.** Use `link_document` with `isPrimary: true` when the shared requirement document is the milestone's primary requirements; otherwise `isPrimary: false` or omit. Use `unlink_document` if a link is wrong (the document stays).
6. **Scope sections only where intended.** `create_scope_entry` / `update_scope_entry` edit client-visible named scope sections on a milestone. Use them for agreed scope changes or clarification, not for new out-of-scope ideas; no delete exists.
7. **Handle new or changed scope.** If the request adds or alters already agreed/locked work, read open change requests, then `create_change_request` with the delta, reason, impact and consequence of declining. Do not edit locked scope or silently absorb it. A decision only exists when `get_change_request` shows it or `decide_change_request` returned `executed`.
8. **Ask and record.** Post one concise `create_comment` if the milestone reader needs the open questions; mention people using `@[Name](user:<id>)` with ids from `list_members`, never invented ids.
9. **Read back and report.** Validate with `get_document`, `get_milestone` (checklist ids and text), `list_documents` (visibility, links). Report what is confirmed, assumed and open; state that no acceptance or approval has occurred.

## Tool rules

- `create_document`: `projectId`, `title`, `markdown`, `kind`, `visibility`, optional `milestoneId`, `clientNonce`. Title max 200; markdown max 64,000; kind is free text max 32 (use `requirement`).
- `update_document`: `markdown` replaces the entire body; send `expectedUpdatedAt` from `get_document`.
- `create_milestone`: `title` (≤200), markdown `description` (≤64,000), optional `status`, dates, estimate, `assigneeUserIds` (from `suggest_assignees`/`list_members`), `phaseNumber`, `version`, `tagIds`, `clientNonce`. `status: "blocked"` requires `statusNote`.
- `update_milestone`: partial fields, but `description`, `assigneeUserIds` and `tagIds` each **replace** the whole value/set. Always include the complete existing checklist when editing the description. Capture `updatedAt` first.
- `toggle_checklist`: requires `itemId` from `get_milestone`, `checked` boolean. Tick only when acceptance evidence exists; requirements agents normally leave all new criteria unchecked.
- `create_scope_entry`/`update_scope_entry`: client-visible markdown; no delete. Use `get_scope_entry` to read one back.
- `create_change_request`: formal ask on client work; check `list_change_requests` first to avoid duplicates. Never call `decide_change_request` on your own authority; it is a formal decision requiring `approve` scope and an explicit instruction.
- Unique `clientNonce` per action (8–64 chars `A-Za-z0-9_-`); reuse only for the identical retry. Never claim posted unless `executed`.

## Decision rules

- **Document vs milestone checklist:** requirements document holds the full requirement set; the milestone description holds the 3–7 acceptance criteria that define that milestone's done.
- **One milestone vs many:** group by user-visible outcome; never create a milestone per requirement or per story.
- **Shared vs internal:** share agreed requirements and acceptance criteria; keep internal estimates, risks, unconfirmed guesses and negotiation notes internal.
- **Assumption vs open question:** if you can proceed safely with a labelled default, record an assumption; if proceeding could build the wrong thing, record an open question and, when blocked, set milestone `blocked` with a specific `statusNote`.
- **Do not silently redefine acceptance:** if the user asks to change criteria on an agreed/locked milestone, raise a change request or ask the owner to unlock (owner/admin only) rather than forcing an edit.
- **No approval simulation:** do not mark a milestone `done`, declare requirements signed off, or claim acceptance from a document write.

## Validation

- `get_document` confirms stored markdown, `kind`, `visibility` and linked milestones.
- `get_milestone` confirms the exact checklist lines and returns item ids; compare count and wording with what was intended.
- `list_milestones` / `get_milestone_board` confirms status, phase, version and lock state remained as expected.
- `get_scope_entry` confirms any scope section; `list_change_requests` / `get_change_request` confirms change-request state.
- Confirm no secret value was written and that every unverified claim is labelled assumption/proposed/not run.

## Failure handling

- `approval_required` / `pending`: stop, name the pending document/milestone/change request, ask the person to approve in the client or Handoff approval inbox. Do not retry with a new nonce or claim it exists.
- `throttled`: wait `retryAfterMs`, retry the same action with the same `clientNonce`; do not create duplicate documents/milestones.
- Stale `expectedUpdatedAt`: re-read with `get_document` / `get_milestone`, merge the human edit (especially checklist lines), explain what changed, retry with the fresh timestamp.
- Locked milestone: `update_milestone` may reject description edits. Do not force; record the decision in a comment or raise a change request; ask an owner/admin to `unlock_milestone` with a reason if appropriate.
- `changed` scope while work is in progress: stop editing scope, create a change request with impact, wait.
- Missing scope or permission error: report the exact limitation; do not seek another tool to bypass permissions.

## Common mistakes

- Bad: "Requirement: fast booking, expected Q1." Good: "FR-1 Customer can book an available slot; NFR-1 p95 create-booking response under 800 ms at 50 concurrent users (target proposed; verification planned)."
- Bad: putting `- [ ]` checkboxes in a brief document and expecting progress tracking. Good: put acceptance checkboxes only in the milestone description.
- Bad: overwriting a milestone description with only the new criteria. Good: read full body, preserve all checklist lines, append under `## Acceptance criteria`.
- Bad: "Client approved the new requirement" after posting a comment. Good: "Change request `cr_12` is open; no decision recorded."
- Bad: asking the user to paste API keys into the requirement doc. Good: "Document depends on `$PAYMENT_API_KEY`; declare the key name and tell the admin to set it in the app."

## Files in this skill

- [references/guide.md](references/guide.md) — requirement taxonomy, acceptance-criteria patterns, checklist rules, edge cases.
- [templates/record.md](templates/record.md) — requirement document and milestone criteria template.
- [examples/example.md](examples/example.md) — worked client-portal scoping scenario with exact tool calls.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios for this skill.
