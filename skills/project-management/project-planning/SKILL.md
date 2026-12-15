---
name: project-planning
description: >-
  Creates an executable Ultra Handoff delivery plan: shapes documents, milestones, phase numbers, owners, dependencies and validation from requirements. Use when turning an idea, brief or feature request into milestones and an ordered plan.
---

# Project Planning

A plan is a small set of outcome-sized milestones that can each be finished, verified and accepted. Ultra Handoff has no task/sprint/phase/version entities; its planning primitives are documents, milestones, milestone phaseNumber/version labels, tags, assignees, scope entries and checklists.

## When to use

- You need a roadmap or milestone plan for a new project/feature.
- Existing plan must be restructured or sequenced.

**Do not use for:** Writing a single milestone description (milestone-management) or pure idea discovery (project-design).

## Scope and non-negotiable rules

- Base scope on verified requirements; label assumptions and unanswered questions.
- Right-size: roughly 3–8 milestones for a small project, 8–15 for medium; split when a milestone cannot be finished and verified in one focused stretch.
- Phases are integer labels (1–999); versions are strings; discover existing values with list_milestone_facets. They are not entities with independent lifecycle tools.
- Tasks are not a separate entity: steps live in named scope entries and checklists within a milestone. Dependencies are written explicitly and are not enforced structurally.
- Show the proposed plan in chat before mass creation unless the user explicitly asked to create it immediately.
- Never invent owners or capabilities. Use suggest_assignees/list_members only when assignment is wanted and supported by information.

## Inputs to establish

1. Goal, users, constraints, requirements/non-goals and acceptance evidence.
2. Existing projects/milestones/docs to extend rather than duplicate.
3. Team information if assignments are in scope.
4. Target dates/version labels only when real.

## Workflow

1. get_agent_context; read project, existing milestones, facets and docs.
2. Define artifacts needed: brief/spec, architecture, ADR, test strategy, runbook.
3. Define milestones as outcomes; for each write outcome, scope boundaries, 3–7 observable checklist criteria, verification method, dependencies, phase number and optional version.
4. Group milestones into phases with a documented goal/exit criteria; avoid tiny phases.
5. Express dependencies in milestone descriptions and order phases accordingly; identify critical path/risks.
6. If assigning, call suggest_assignees per milestone and note reasons/uncertainty; never invent availability.
7. Present plan; on confirmation create docs first or milestones with nonces; validate by reading board/facets, then linking docs.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `create_milestone` / `update_milestone` | Title ≤200, markdown description ≤64k, phaseNumber, version, dates, estimate, assignees, tags, status. |
| `list_milestone_facets` | Use existing phase numbers, versions and tags before inventing values. |
| `create_document` / `link_document` | Brief/spec/plan artifacts and milestone links. |
| `suggest_assignees` | Ranked candidates with reasons; never exposes rates/contact. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Outcome-sized milestones, not one per technical layer or commit.
- Foundational work (discovery, design, environments, CI) precedes feature delivery but stays outcome-focused.
- Always include verification and deployment/launch/handover where relevant.
- A phase is a meaningful delivery stage or release boundary, not an arbitrary group of five tasks.

## Validation

1. Plan read-back shows milestones, phases, versions, owners and links as intended.
2. Each milestone has observable acceptance criteria and no duplicate.
3. Assumptions/risks/dependencies are visible, not only in chat.
4. Any pending creations are reported as pending.

## Failure handling

- approval pending — list pending items, do not duplicate.
- partial creation — read board and resume only missing items.
- unknowns block planning — state assumptions or ask targeted questions.

## Common mistakes

| Bad | Good |
|---|---|
| Creating 25 step-sized milestones | Group into 5 outcome milestones. |
| Claiming phases/sprints are created entities | Say phaseNumber labels and document goals. |
| Assigning arbitrary members | Use real data or leave unassigned and say why. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
