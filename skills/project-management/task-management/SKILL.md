---
name: task-management
description: >-
  Breaks milestone work into actionable task-like steps honestly within Ultra Handoff constraints: named scope entries, checklist acceptance items, milestone fields and dependencies in prose. Use when creating, clarifying or tracking work steps when no separate task entity exists.
---

# Task Management

Ultra Handoff MCP has no task entity. A milestone is the assignable/status-bearing unit. Within it, scope entries hold named work sections, markdown checklists hold acceptance items tracked by toggle_checklist, and description prose holds technical detail/dependencies.

## When to use

- A milestone needs a concrete breakdown of steps, technical details and acceptance criteria.
- Someone asks to create or assign a task; choose the supported representation and state limits.

**Do not use for:** Claiming a separate task/subtask object with status, owner or dependency links, or project-level planning.

## Scope and non-negotiable rules

- Never invent create_task or per-step status/assignee tools.
- State the representation: milestone-owned, scope sections and checklist criteria. If the user needs independent assignment/status per task, explain it requires separate milestones or the web app capability if any (not via MCP).
- Each checklist line must be observable and testable; technical implementation detail belongs in description/scope or linked docs, not as fake acceptance.
- Move steps to independent milestones only when they are independently deliverable, assignable and verifiable.
- Dependencies remain explicit prose; no structured graph.

## Inputs to establish

1. Parent milestone outcome and existing description/scope/checklist.
2. Step details: objective, scope, technical notes, acceptance, tests, dependencies.
3. Whether any step genuinely deserves its own milestone.

## Workflow

1. get_milestone and linked docs.
2. If splitting into a separate milestone is justified, follow milestone-management; otherwise keep steps under parent.
3. Draft scope entry (named section) for substantial requirements and checklist criteria for outcomes.
4. Update milestone description preserving all existing content via update_milestone with expectedUpdatedAt; or create_scope_entry/update_scope_entry.
5. Verify description and checklist ids via get_milestone. Track progress only at milestone status + checklist level.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_milestone` | Current description, scope entry ids, checklist ids, updatedAt. |
| `create_scope_entry` / `update_scope_entry` | Named client-visible work section; no delete. |
| `update_milestone` / `toggle_checklist` | Description replacement; checklist tick by item id. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- One scope entry per coherent work area (data model, API, UI, migration), not every file change.
- Acceptance as `- [ ]` under a clear heading; ticking only after evidence.
- Per-step blockers go in comments/milestone statusNote; there is no step status object.
- If tasks truly need separate ownership/status, create separate milestones and express ordering.

## Validation

1. Every step maps to a scope section or criterion or is explicitly identified as technical note.
2. Checklist items observable, no duplicate criteria.
3. User understands steps are not independently tracked entities.

## Failure handling

- Milestone locked — cannot change scope/description; tick criterion still works, otherwise ask admin.
- scope entry update needs content approval — report pending.
- stale description — re-read and merge.

## Common mistakes

| Bad | Good |
|---|---|
| Calling a checklist item a task with its own status | Describe it as an acceptance criterion only. |
| Grepping commit-sized steps into 20 checklist items | Use 3–7 outcome criteria and scope sections. |
| Assigning a task to someone other than milestone assignee | Assign the milestone or split a milestone. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
