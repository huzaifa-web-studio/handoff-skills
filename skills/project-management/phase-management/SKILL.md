---
name: phase-management
description: >-
  Organizes Ultra Handoff delivery into phases using milestone phaseNumber labels, milestone assignment and phase-goal documentation. Use when grouping or sequencing milestones into stages without inventing a phase entity.
---

# Phase Management

Phases in Ultra Handoff are numeric labels on milestones (`phaseNumber` 1–999). There is no create_phase tool, phase status, owner, date or completion object. `list_milestone_facets` shows which numbers exist.

## When to use

- A plan needs logical delivery stages or milestones need phase numbers.
- A phase goal, exit criteria or review must be documented.

**Do not use for:** Claiming to create phase objects or tracking phase-level workflow that the API does not support.

## Scope and non-negotiable rules

- Use positive integer phaseNumber on create_milestone/update_milestone; keep numbering consistent and contiguous unless a documented reason exists.
- Document phase goal, scope, exit criteria and review notes in a project doc (for example "Phase plan") and reference phaseNumber.
- Phase completion is inferred by you from milestone statuses; do not claim a stored phase status.
- Renaming/reordering is a convention: update milestones with fresh reads and complete current values; no bulk operation.
- No phase deletion; numbers with milestones cannot be safely removed via MCP.

## Inputs to establish

1. Existing phases via list_milestone_facets and milestone distribution via list_milestones/get_milestone_board.
2. Planned phase goals and exit criteria.
3. Any affected attachments/links/version expectations.

## Workflow

1. Read facets and milestones in scope.
2. Decide phase count by meaningful delivery stages (foundations, core delivery, hardening/release, etc.) not arbitrary size.
3. Create a phase-plan doc with goals, entry/exit criteria, milestones and review points.
4. Assign milestones to phaseNumber via create_milestone/update_milestone; verify.
5. When changing a phase number, read full milestone first, preserve description and pass expectedUpdatedAt.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_milestone_facets` | Existing phase numbers. |
| `update_milestone` / `create_milestone` | Set phaseNumber; no phase entity operation. |
| `create_document` / `update_document` | Phase goals and exit criteria. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Prefer 1–4 phases for a medium project; fewer for small.
- Do not create a phase with no distinct exit decision.
- Phase 0-style foundation phase is useful only if discovery/architecture is real work with deliverables.
- Changing numbers for many milestones is multiple individual updates; handle partial failures explicitly.

## Validation

1. Phase plan doc matches milestone phaseNumbers from facet/read-back.
2. Every phase has a goal and observable exit criteria.
3. No claim that phase status or completion is stored separately.

## Failure handling

- Facet still shows old number after update — re-read; report discrepancy.
- pending updates — report per milestone.
- Conflicting convention from human — ask before renumbering.

## Common mistakes

| Bad | Good |
|---|---|
| Saying "Phase 2 is complete" without stored phase status | Say "all Phase 2 milestones meet their exit criteria" and cite reads. |
| Creating one phase per milestone | Group into coherent stages. |
| Bulk renumbering without reading | Read and update individually with concurrency checks. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
