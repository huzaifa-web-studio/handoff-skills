---
name: project-status-reporting
description: >-
  Produces evidence-based Ultra Handoff status reports: what is done, in progress, blocked, next, risks and confidence, using board, milestones, checklists, docs, comments and time. Use for weekly updates, delivery reviews, "where are we" and handover snapshots.
---

# Project Status Reporting

Status is a report from stored evidence, not memory. Read the latest board and relevant details, separate facts from interpretation, and show uncertainty.

## When to use

- Someone asks for project/milestone status, progress, what is left or delivery confidence.
- You need a weekly/stakeholder report or read-only audit before a review.

**Do not use for:** Writing a plan (project-planning) or claiming progress without reading current records.

## Scope and non-negotiable rules

- Read current board/milestones/docs before reporting; state the time/window of the snapshot.
- Done means status done with evidence where relevant; do not count testing/ready as done.
- Blocked items must include why, who can unblock and since when if known.
- Checklist progress is item counts from get_milestone, not percentage of truth; report counts with context.
- Time is tracked actuals from time tools, not an estimate of remaining work or capacity. Client visibility limits apply.
- No fake confidence score; if you give RAG status, define the rule and apply consistently.

## Inputs to establish

1. Project id and report audience/window.
2. Scope: whole project, phase, version, milestone set or date range.
3. Whether time data is wanted and the range/timezone.

## Workflow

1. get_agent_context; get_project.
2. list_milestone_facets for phase/version grouping; get_milestone_board or list_milestones for current state.
3. Read key milestones get_milestone for checklist counts, blockers, linked docs and dates.
4. list_documents for evidence reports; list_comments for recent decisions/blockers only when needed.
5. If time requested: get_project_time or get_milestone_time with ISO from/to; interpret with visibility caveat.
6. Compute transparent aggregates from the read set. Report facts, blockers, next steps, risks, stale/missing evidence. State what could not be read.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_milestone_board` / `list_milestones` | Primary status source with filters and exact column totals. |
| `get_milestone` | Checklist ids/status counts, scope, links, statusNote. |
| `list_documents` | Evidence/report existence; not proof of contents until get_document. |
| `get_project_time` / `get_milestone_time` | Tracked seconds vs estimate for range; limits per role. |
| `get_change_request` list | Open scope changes affecting delivery. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Use status lifecycle terms exactly; define RAG only if used (e.g., Red = any blocking risk without owner/date, Amber = at-risk criterion, Green = evidence for all in-scope exit criteria).
- Counts: total by status, blocked list, checklist items checked/total for sampled or all in-scope milestones. Say "X of Y" not "80% done" unless defined.
- Highlight undocumented completion: status done with unchecked criteria or no evidence is a risk, not success.
- Suggest decisions/actions with owners only when evidence supports them.

## Validation

1. Every number/status maps to a read result and timestamp.
2. Unknowns and stale data explicitly named.
3. Report answers the question and fits audience visibility.
4. No claims that external testing/deployment happened absent evidence.

## Failure handling

- empty board/project — report zero and scope limitations.
- truncated page — fetch more using cursor/filters before totals.
- permission denied on time/docs — state gap, do not estimate values.
- one read fails — report partial with exact missing area.

## Common mistakes

| Bad | Good |
|---|---|
| Saying "about 80% done" from vibes | Report counts by status and checklist evidence. |
| Calling ready/in_testing done | Keep statuses distinct. |
| Treating tracked hours as remaining capacity | Use tracked actuals vs estimate only. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
