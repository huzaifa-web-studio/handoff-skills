---
name: project-completion-workflow
description: >-
  Closes and hands over an Ultra Handoff project: verify completion criteria, resolve or account for remaining work, produce handover docs, final status report, obtain authorization, mark milestones appropriately and archive only on explicit confirmation. Use for project completion or handover.
---

# Project Completion Workflow

Completion is verified, not declared. Compose project-status-reporting, documentation-review, documentation-master, project-communication, testing-and-qa and milestone-management. Use only tools that add value.

## When to use

- A project/phase is reported finished and needs evidence-based closure and handover.
- A client/team is taking ownership and needs complete records.

**Do not use for:** Mid-project release planning (feature-release-workflow) or merely writing one final comment.

## Scope and non-negotiable rules

- Read current board/milestones/docs/change requests/time as needed; every acceptance claim needs evidence. Do not assume no open items because user says done.
- Do not mark done/archive without proper authority/confirmation. Archiving makes project read-only and reversible with unarchive_project; never equate it with delete.
- Outstanding work must be recorded as remaining milestones, blocked status with reason, or explicitly accepted/deferred by an authorized owner. The agent cannot accept risk/deferral for client.
- Shared handover docs are client-visible; no secrets/internal-only risk notes unless approved. No delete exists for old docs; mark superseded content via update if appropriate.
- No MCP file export/zip, repo transfer, billing/contracts or member management. Handover means records in Handoff and clear pointers to external systems.

## Inputs to establish

1. Project id, completion scope/criteria and intended audience for handover.
2. Definition of done/requirements docs and milestone acceptance evidence.
3. Known remaining work, blockers, change requests, external dependencies.

## Workflow

1. get_project; list_milestone_facets; list_milestones with status all; get_milestone_board for overview.
2. For each in-scope milestone read get_milestone: status, checklist evidence, blocked notes, linked docs. Read docs needed, list CRs and unresolved blockers.
3. Build completion gap report: what is evidenced done, what is not, what is untested/not covered. Ask for missing acceptance evidence and authorized decision on any remaining item.
4. Create/update handover package (internal + client-safe): overview, architecture/links, docs index, setup/runbooks, env key list/owners (no values), verification summary, known limitations, support/escalation roles, remaining/accepted items, where source lives. Review shared docs.
5. Send/record final status communication; update milestones to done only where evidence + authority, otherwise keep accurate status/blockers. Create follow-up milestones/docs for remaining accepted work rather than hiding it.
6. Only after explicit user authorization, call archive_project; verify list_projects/get_project reflects archived and explain restore. If authorization missing, stop before archive.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_milestone_board` / `get_milestone` | Evidence and gaps. |
| `list_documents` / `get_document` / `create_document` / `update_document` | Handover docs and review; no delete. |
| `list_environment_keys` | Key inventory/owners metadata; never values. |
| `get_project_time` (optional) | Actuals summary with visibility caveat. |
| `create_comment` / `send_message` | Handover notification and final summary. |
| `archive_project` / `unarchive_project` | Reversible read-only state; explicit confirmation only. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Completion criteria are defined before verdict; if project has no formal definition, derive candidate from brief and confirm with user.
- Separate delivered vs accepted vs deployed vs supported. Do not collapse.
- Handover should let a new person find what exists and who to ask; no invented contact details.
- Open items can be acceptable only with named owner and explicit acceptance; list them prominently.

## Validation

1. Gap report accounts for every milestone/requirement in scope; no unsupported done.
2. Handover doc read-back is accurate, reviewed and client-appropriate.
3. Authorization for closure/archive explicitly recorded; no archive without it.
4. Env docs contain no secret values; final report separates verified/unverified.

## Failure handling

- missing acceptance evidence — do not mark done/archive; report gap.
- write pending approval — doc/milestone not saved; report.
- archive fails or permissions — report state, do not try delete.
- RC/docs update stale — re-read and merge.

## Common mistakes

| Bad | Good |
|---|---|
| "User says done" → archive immediately | Verify evidence and ask explicit archive confirmation. |
| Handover doc listing all env values | List key names, owners, placeholders only. |
| Hiding unfinished milestones in deleted docs | No delete; keep truthful status and disclose remaining work. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
