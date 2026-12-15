---
name: dependency-management
description: >-
  Identifies and manages dependencies between Ultra Handoff milestones and external prerequisites, expressed explicitly in milestone/scope text and sequencing because no structured dependency graph exists. Use when sequencing work, finding blockers or planning handoffs.
---

# Dependency Management

Ultra Handoff MCP stores no dependency relation between milestones. Dependencies exist as clear written statements in descriptions/scope plus actual status/scheduling choices. Treat them as a managed convention, not enforced graph.

## When to use

- Milestones must follow an order or rely on decisions, access, environments or external deliverables.
- Work is blocked by a prerequisite; you need critical path/ordering analysis.

**Do not use for:** Claiming dependency enforcement, automatic scheduling, Gantt/critical-path tools or task-level dependency objects.

## Scope and non-negotiable rules

- Never invent link_dependency tools or imply the board blocks out-of-order starts.
- Check current milestone status, phase, dates and descriptions before asserting dependencies.
- For each dependency, state predecessor, what is needed, owner, status evidence and impact if delayed.
- Prefer predecessor outcome milestones over internal step coupling.
- Circular dependencies are a planning error — detect and resolve.

## Inputs to establish

1. Milestones in scope with descriptions, statuses, phase/version/dates/assignees.
2. Known external prerequisites (access, vendor, decision, environment).
3. Evidence of completion or blockers from comments/docs.

## Workflow

1. Read board/list milestones; read detailed descriptions of candidates.
2. Build a dependency list: milestone → prerequisite → type (finish-to-start, decision, access, content) → evidence.
3. Check for cycles, orphan prerequisites and unowned blockers.
4. Record dependencies in the dependent milestone description/scope (preserving content and using expectedUpdatedAt) and/or a plan doc.
5. Order work by dependencies; use status blocked + statusNote when an active milestone cannot proceed.
6. Validate by reading back descriptions/statuses and tracing critical path.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_milestone` / `get_milestone_board` | Source of current state, descriptions and phases. |
| `update_milestone` | Write dependency prose/statusNote; description replaces whole body. |
| `create_scope_entry` | Named "Dependencies" section if suitable. |
| `create_document` | Dependency map/critical path record. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Make the needed condition observable: "API contract v2 accepted" not "backend done".
- A pending approval/decision is a dependency with an owner; record default action if no response.
- Only mark milestone blocked when it truly cannot progress; specify unblock owner and fallback.
- If a prerequisite is outside the project, name the external owner without inventing contact details.

## Validation

1. Every asserted dependency points to a real milestone id or explicit external item and condition.
2. Read-back descriptions reflect the dependency; statuses do not contradict.
3. No cycle; critical path and unowned blockers visible.

## Failure handling

- description update stale — re-read and merge.
- dependency target missing — confirm with user rather than assuming deleted; no delete exists.
- approval pending — report dependency text not yet recorded.

## Common mistakes

| Bad | Good |
|---|---|
| Assuming phase order enforces dependencies | Write explicit conditions and verify predecessor status. |
| Saying "blocked on backend" | Name precondition, owner and evidence needed. |
| Editing only one side and losing context | Update dependent milestone full description and verify. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
