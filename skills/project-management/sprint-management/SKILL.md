---
name: sprint-management
description: >-
  Runs bounded iterations in Ultra Handoff using documented milestone phaseNumber/version conventions, suggested assignment and time evidence — without pretending sprints, capacity or velocity are product entities. Use when asked to plan or review a sprint/iteration.
---

# Sprint Management

MCP has no sprint entity, sprint dates, backlog object, capacity hours or velocity field. The honest approach is a written iteration convention: select milestones, label them consistently (for example version `2026-S12` or phaseNumber), document the timebox/goal in a project doc, and manage commitments at milestone level.

## When to use

- A team wants a two-week/one-week iteration built from Handoff milestones.
- A sprint review needs evidenced completed/remaining work and time actuals.

**Do not use for:** Claiming stored sprint objects, story points, capacity planning, automatic carry-over or velocity forecasting.

## Scope and non-negotiable rules

- State the limitation before proposing the convention; do not say "created sprint" as if stored.
- Never invent team capacity, velocity or focus factor. If hours are supplied by a responsible person, record them as an explicit manual assumption with source, not computed fact.
- Time actuals come from get_milestone_time/get_project_time and are not the same as effort remaining or capacity.
- Carry-over is manual: update milestone phase/version/status after review with fresh reads; no bulk move exists.
- Only real members can own milestones; availability profiles are signals, not guaranteed allocation.

## Inputs to establish

1. Why the team wants an iteration and who owns the commitment.
2. Candidate milestones from board/backlog-like todo list, their estimates and dependencies.
3. Any explicitly supplied team capacity/holiday data and iteration length.
4. Existing convention docs and version labels from facets.

## Workflow

1. Read board/list milestones, facets, existing iteration doc if any.
2. Propose a documented convention: timebox boundary, goal, selection rule, label scheme (respect existing version/phase patterns), review date.
3. For each candidate show estimateMinutes, dependencies, owner evidence; ask what work must be left out if no real capacity figure.
4. If authorized, create an iteration doc with create_document and label selected milestones via update_milestone; verify.
5. During iteration use status/comments/blockers/time reads. At review compute completed/not completed from evidence; do not compute story points or velocity.
6. Record carry-over decisions and update labels after explicit confirmation.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_milestone_board` / `list_milestones` | Candidates and current status. |
| `list_milestone_facets` | Existing versions/phases to stay consistent. |
| `create_document` / `update_document` | Iteration plan with manual assumptions/source. |
| `update_milestone` | Set version/phase/owner; individual replacement writes. |
| `get_project_time` / `get_milestone_time` | Actual tracked time, not capacity. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Choose one label scheme per project; do not overload phaseNumber and version inconsistently.
- An iteration should contain coherent outcomes that fit the timebox; if capacity is unknown, plan for the highest-priority verifiable slice and state uncertainty.
- Velocity requires consistent historical data that this tool set does not define; decline to fabricate it; offer simple counts of completed milestones if useful with formula.
- Carry-over items must keep their dependencies and status visible.

## Validation

1. Iteration doc exists and matches labels selected; every selected milestone has the agreed label.
2. No fabricated capacity or velocity; manual inputs attributed.
3. Completed/carry-over claims backed by milestone evidence.

## Failure handling

- no capacity supplied — ask or treat as unknown; do not produce false precision.
- stale label update — re-read/reapply.
- pending confirmation — list items not yet in iteration.

## Common mistakes

| Bad | Good |
|---|---|
| Creating "Sprint 12" entity | Document a timebox convention and label milestones. |
| Turning estimateMinutes into committed capacity | Present estimates and ask for real capacity; record assumptions. |
| Saying velocity is 34 points | Explain no story points/velocity; offer evidenced milestone counts. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
