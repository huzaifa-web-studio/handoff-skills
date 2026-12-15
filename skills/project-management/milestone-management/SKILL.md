---
name: milestone-management
description: >-
  Creates and maintains Ultra Handoff milestones: outcome and scope descriptions, accepted statuses, dates, estimates, assignees, phase/version labels, tags, checklists, scope entries and locks. Use for any milestone creation or update.
---

# Milestone Management

A milestone is Handoff's unit of planned and delivered work. Its markdown description is the requirement; `- [ ]` lines become the tracked checklist. Use scope entries for named sections when needed.

## When to use

- You need to create a milestone, refine its scope, tick acceptance criteria, update status/dates or lock it.

**Do not use for:** Project-wide roadmap design (project-planning) or comment discussions (task-comments).

## Scope and non-negotiable rules

- Read the milestone with get_milestone before updating; keep its updatedAt for concurrency.
- update_milestone replaces title/description/assignee sets/tag sets when supplied. Read and preserve the full description; send full assigneeUserIds/tagIds sets.
- Statuses: todo, in_development, in_testing, ready, in_review, blocked, done, cancelled. blocked/cancelled require a statusNote per API. Use honest evidence-based transitions.
- Checklist items come from description task-list lines; tick via toggle_checklist with item ids from get_milestone. Ticking works while locked.
- lock/unlock are project owner/admin only and stop scope/description changes.
- No delete, task entity or structured dependencies.

## Inputs to establish

1. Project id and whether a duplicate milestone already exists.
2. Outcome, scope/non-goals, 3–7 observable checklist criteria, verification method, dependencies and risks.
3. Phase/version/tag ids from list_milestone_facets if used.
4. Assignees only from suggest_assignees/list_members with justification.

## Workflow

1. get_agent_context; list_milestones/search to check duplicates and facets.
2. Create with create_milestone: concise outcome title, markdown description with context, scope, `- [ ]` acceptance, dependencies, verification notes.
3. Read back get_milestone; capture checklist ids, updatedAt, branchName if relevant.
4. Update metadata/status via update_milestone with expectedUpdatedAt; never put approval-gated scope changes through without honoring result.
5. For accepted criteria, obtain evidence before toggle_checklist checked:true. Blocked/cancelled sets statusNote with reason.
6. Verify board/facets/read-back.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `create_milestone` | projectId,title,description,status?,statusNote?,dates?,estimateMinutes?,assigneeUserIds?,phaseNumber?,version?,tagIds?,clientNonce. |
| `update_milestone` | Partial update; description and id sets replace; pass expectedUpdatedAt and full sets. |
| `get_milestone` / `toggle_checklist` | Source of criterion ids; only tick after evidence. |
| `create_tag` / `lock_milestone` / `unlock_milestone` | Tag creation then complete tagIds set; locks admin-only. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Titles describe an outcome, not a ticket number or activity only.
- Checklist criteria observable ("POST /preferences rejects unknown channel with 422"), not "works well".
- Use scope entries for substantial named requirement sections; checklist is for acceptance.
- Estimate is minutes and is not a promise; record assumptions.
- Status changes must not claim review/completion without evidence.

## Validation

1. Read-back confirms fields, full description/checklist and sets.
2. Checklist ticks have evidence.
3. No unapproved scope change; blocked/done/cancelled rationale present.

## Failure handling

- approval pending — report; do not assume milestone exists.
- stale — re-read and merge human edits.
- locked — do not bypass; ask admin to unlock or raise CR.

## Common mistakes

| Bad | Good |
|---|---|
| Sending only a changed paragraph as description | Send complete merged description. |
| Passing only one assignee id | Pass the complete assignee set. |
| Ticking checked without evidence | Attach evidence before ticking. |

## Recording file changes

When repository files were actually changed for a milestone, record the staff-only Files changed summary with `record_milestone_file_changes` after the work and before the final reply. Group files by the shared reason that caused them, use plain-language one-sentence summaries with no code, function names, line numbers or diffs, and use `mode: "append"` for a normal report. Limits: 50 groups, 200 files per group, 500 files total. Use `mode: "replace"` only to rewrite the whole record; replace with an empty groups array clears it and needs explicit confirmation. No MCP tool reads this tab back, so verify only the executed result. See the `file-change-recording` skill for the full rules.

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
