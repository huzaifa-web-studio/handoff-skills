---
name: feature-development-workflow
description: >-
  Plan and shepherded a new feature from an existing Ultra Handoff project through inspection, requirements, architecture and diagrams, phased milestones with acceptance checklist items, dependencies, assignment, implementation notes and acceptance evidence. Use when someone says "add a feature to this Handoff project", "build feature X in the existing project", "plan this feature", "create milestones for this feature", or asks how a feature fits the current plan. Handles milestones, documents, diagrams, scope entries, comments and checklists. Does not perform repository work or deployment.
---

# Feature Development Workflow

## When to use

Use when a feature request lands on an **existing** project and must be shaped into Handoff records and tracked to acceptance.

- Activates on: "add a feature to this project", "plan feature X", "break this feature into milestones", "write the tech spec for X", "we need an API change for X".
- Do not use for a brand-new project (`new-project-setup`), documentation-only refresh (`project-documentation-workflow`), a single architectural choice (`technical-decision-workflow`), debugging a defect (`bug-investigation-workflow`), or release execution (`feature-release-workflow`).
- If the request changes scope already promised in a locked or accepted milestone, use the change-request path, not silent editing.

Load companion skills when installed; apply the inline rules regardless:

- Step 1–2: `project-design`, `requirements-engineering`, `project-status-reporting`
- Step 3: `software-architecture`, `api-design`, `database-design`, `security-review`, `technical-documentation`
- Step 3 docs/diagrams: `documentation-master`, `document-formatting`, `documentation-linking`, `diagram-master`, `diagram-creation`, `diagram-editing`, `diagram-types`, `diagramming-best-practices`
- Step 4–5: `project-planning`, `milestone-management`, `phase-management`, `task-management`, `dependency-management`, `task-assignment`
- Step 6: `project-messaging`, `task-comments`, `mentions-and-notifications`
- Step 7–8: `testing-and-qa`, `code-review`, `security-review`, `project-status-reporting`

## Scope and non-negotiable rules

- Ultra Handoff MCP creates and updates records only. Writing code, branches, commits, pull requests, tests, CI and deployment happen in external tools and must be described honestly: "recorded from what you reported", never "I ran the tests".
- Start with `get_agent_context` when scopes, approval mode or budget are unknown.
- Writes count only on `status: "executed"`. `approval_required` / `pending` need a person to approve; `throttled` needs a retry after `retryAfterMs` with the same `clientNonce`.
- No delete tools exist. Use corrections, `unlink_document` for wrong links, `withdraw_change_request` for open scope requests, or archive where offered.
- No task, sprint, phase, version or dependency entities exist. Phases are `phaseNumber` labels on milestones; versions are `version` labels; tasks are milestone descriptions with scope sections and `- [ ]` checklist items; dependencies are text inside the milestone.
- Never write secret values anywhere. Reference `$KEY` names only.
- Never mark `done` unless acceptance was actually recorded and authorized; `ready` means verified.
- Do not force tools. Skip diagrams, comments, timers or tags when they add no value to the request.

## Inputs to establish

Read before deciding:

1. **Project and capabilities** — `list_projects` / `get_project` (also caller capabilities).
2. **Existing plan** — `list_milestones` (`status: "all"`, page through), `list_milestone_facets` (phase numbers, versions, tags), `get_milestone` for neighbors.
3. **Existing docs and diagrams** — `list_documents`, `get_document` if relevant, `list_diagrams`. Do not duplicate an existing spec.
4. **The feature request** — user-visible outcome, acceptance criteria, constraints, dependencies, priority/order, owner if known, target phase/release label if known.
5. **Scope boundary** — is this new work, a refinement of unfinalized work, or a change to agreed/locked/accepted work?
6. **Evidence already available** — existing issue links, mockups, API contracts, security constraints. Never invent them.

Ask only what changes the plan. If details are absent, record explicit open questions in the requirement document and mark assumptions. Stop if the target project cannot be identified or multiple projects match ambiguously.

## Workflow

1. **Inspect existing state.** Call `list_projects` (search by project name if needed) and `get_project` for the chosen id. Run `list_milestones` with `status: "all"` and `list_milestone_facets`. Check `list_documents` with a search term for the feature and `list_diagrams`. Summarize what already exists and whether this feature overlaps an existing milestone or document.
2. **Classify the request.** If the feature alters an agreed, accepted, or locked milestone's scope, go to step 2a. Otherwise continue to step 3.
   - **2a. Scope change path:** call `list_change_requests` first; if none covers it, `create_change_request` with title, delta, reason, impact, proposed approach and alternative. Wait until `decide_change_request` returns `executed` (a formal decision; never fake it, never call `decide_change_request` on behalf of a person unless explicitly authorized and the tool reports executed). Only after an accepted decision, continue. If declined, stop and record the alternative.
3. **Write or update requirements.** For a new feature, `create_document` with `kind: "requirement"`; for an existing spec, read it with `get_document` and `update_document` with `expectedUpdatedAt` and the full merged body. Include problem/outcome, user stories or numbered requirements, acceptance criteria, non-functional requirements, out of scope, assumptions, open questions. Choose `visibility: "shared"` only if the client should read it; otherwise `internal`. Use a companion requirements skill for deeper elicitation if installed.
4. **Design only as needed.** For non-trivial changes, add or update an architecture/API/data note (`kind: "reference"` or `"note"`, usually `internal`) and/or a diagram. Before any diagram write, call `get_diagram_catalog`, `list_diagram_shapes` and `get_diagram_template` for the kind. Use `create_diagram` with verified shapes or `useTemplate: true`; edit existing diagrams with `edit_diagram` + `expectedUpdatedAt` from `get_diagram`; never call `set_diagram_graph` when a small edit suffices. For a simple feature, skip diagrams and extra docs.
5. **Shape milestones, phases and tasks.** Use the phases as numeric `phaseNumber` labels; add a milestone in the phase it belongs to, or update an existing unfinalized milestone. A milestone is the work unit: 1 outcome per milestone, description with context, definition of done, 3–7 observable `- [ ]` acceptance items, technical notes, explicit dependency text, and evidence commands. Do not create one milestone per file or task. When work is already inside a milestone, use `update_scope_entry` / `create_scope_entry` only for agreed scope sections, or update the milestone description with `expectedUpdatedAt`; put actionable steps as checklist lines. Steps (not separate entities) are the "tasks".
6. **Record dependencies.** Write ordering and external dependencies as explicit text in the milestone description (for example "Depends on `mil_...`: token endpoint must exist"; "External: design assets needed before UI polish"). Verify ordering via `list_milestones` / `get_milestone_board`; never imply the board enforces dependencies.
7. **Assign owners only from facts.** If ownership matters and member info is available, call `suggest_assignees` with `skills`/`text` or `list_members`. Pass returned user ids in `assigneeUserIds` (this replaces the whole set on update). Existing members only; no invite or role change. If no owner data, leave unassigned and note it.
8. **Record implementation notes as work happens (external).** The environment performs code changes, commits, PRs and tests. Record only verified facts supplied by the person or observed in an external tool: comment on the milestone with what changed and links, or create/update a `kind: "note"` document. Include `$KEY` references for environment keys, commands run and their outcomes. If an environment key is missing, check `list_environments` / `list_environment_keys`, declare the key if missing via `create_environment` then `create_environment_variable`, and state a person must set the value.
9. **Acceptance and status.** Move status truthfully with `update_milestone` + fresh `expectedUpdatedAt` (e.g. `in_development` → `in_testing` → `ready`). Tick checklist items with `toggle_checklist` only when evidence exists. Record acceptance evidence as `create_document` `kind: "test"` linked via `link_document` (or `milestoneId`). Set `done` only when acceptance was explicitly recorded and authorized by the person; `blocked` requires a `statusNote`. NEVER claim tests passed unless someone actually ran them.
10. **Verify.** Re-read `get_milestone` (checklist states, linked docs, status), `list_milestones` filtered by phase/version, `list_documents`/`get_document`, `list_diagrams`/`get_diagram`. Report ids, status, open questions, external steps not performed, and any pending approvals.

## Tool rules

- `get_milestone` before any `update_milestone`; pass `expectedUpdatedAt` and only fields that change. `description`, `assigneeUserIds` and `tagIds` replace the whole value/set — read and re-send complete values.
- `statusNote` is required when status is `blocked`. Valid statuses: `todo`, `in_development`, `in_testing`, `ready`, `in_review`, `blocked`, `done`, `cancelled`.
- `create_document` markdown ≤64,000 chars; `kind` is free text ≤32; default visibility `internal`; `update_document` replaces the markdown and needs `expectedUpdatedAt`.
- `create_diagram` / `edit_diagram` / `update_diagram` / `layout_diagram`: catalog, shapes and template first; use `expectedUpdatedAt` from `get_diagram`; `edit_diagram` merges data by default.
- `create_scope_entry`/`update_scope_entry` are client-visible scope text; do not use scope entries to sneak new scope past a change request.
- `create_comment` is client-visible; mentions are `@[Name](user:<id>)` with real ids from `list_members`. Edit only your own comment with `update_comment`.
- `suggest_assignees` never returns contact/rate info; do not ask for it.
- Every write uses a unique `clientNonce` (8–64 chars). Reuse only for an identical retry. Wait `retryAfterMs` when throttled; wait for approval when `approval_required`/`pending`.

## Decision rules

| Question | Rule |
| --- | --- |
| New milestone vs scope entry/checklist | New user-visible outcome → new milestone. Extra steps inside an agreed outcome → checklist/description update (if unlocked) or scope entry for agreed scope only. |
| Change request needed? | Yes when changing agreed/locked/accepted scope, dates or deliverables. Not for clarifications that stay inside agreed scope. |
| Diagram needed? | Only if a flow, model, sequence or architecture is clearer visually. Skip for small UI tweaks or copy changes. Always discover catalog/shapes/template first. |
| Document visibility | `internal` by default; `shared` only when the client should read requirements or design. |
| Phase placement | Use existing phase numbers from `list_milestone_facets` when sensible; introduce a new integer only with a documented phase goal. |
| Version label | Set `version` only if the person named a release; never invent labels or claim a release shipped from a label. |
| Owner | Only existing member ids from `suggest_assignees` / `list_members`; otherwise leave unassigned. |
| Forced ceremony | Skip timers, tags, comments, channels and diagrams unless the task benefits. |

## Validation

- `get_milestone` confirms description markdown, checklist item ids, linked documents, status and `updatedAt`.
- `list_milestones` with `status: "all"` and filters (`phaseNumbers`, `versions`, `search`) confirms placement and dependencies text in descriptions.
- `list_documents` and `get_document` confirm requirement/test docs, kind, visibility and link.
- `list_comments` confirms posted updates; `get_document` confirms any changed doc.
- `list_diagrams` and `get_diagram` confirm diagram title, visibility, node/edge counts and `updatedAt`.
- State explicitly what is verified in Handoff versus what was reported from external code/test work.

## Failure handling

- **`approval_required` / `pending`:** not done. Report the pending action and wait for approval in Handoff; do not create dependent records (for example a test doc linked to an unapproved milestone).
- **`throttled`:** wait `retryAfterMs`; retry the identical call with the same nonce. Do not duplicate create calls.
- **Stale `expectedUpdatedAt`:** re-read `get_document` / `get_milestone` / `get_diagram`, merge your change into the newer content, retry with the fresh timestamp and a new nonce.
- **Locked milestone:** updates to scope/description may fail. Do not unlock unless the person asks and has owner/admin rights; use the change-request path.
- **Partial failure:** re-read each collection (`list_milestones`, `list_documents`, `list_diagrams`) and resume only missing items. Report exactly what exists.
- **Change request open/declined:** stop scope work on that item, state what is waiting or declined, and work only on unaffected items.
- **Missing environment key:** declare the key name and note, say who must set the value, and do not claim the feature is verified end to end.
- **Tool/server error:** stop dependent writes, preserve succeeded records, re-read before retrying.

## Common mistakes

- Bad: "Build this into milestone X" by silently rewriting an accepted milestone. Good: raise a change request, wait for `executed` decision, then update.
- Bad: creating a `create_task` call or a fake dependency API. Good: milestone description with a `- [ ]` checklist and a `## Dependencies` text block.
- Bad: marking a milestone `done` because the code was written. Good: `ready` after evidence; `done` only after recorded, authorized acceptance.
- Bad: "Tests pass" with no external run. Good: "Test evidence recorded from your run of X: …" or "not yet run".
- Bad: creating a diagram with guessed shape ids. Good: `get_diagram_catalog`, `list_diagram_shapes`, `get_diagram_template` first.
- Bad: ticking checklist items before verification. Good: tick only observed, evidenced outcomes.
- Bad: forcing tags, timers, channels and comments on every feature. Good: only artifacts that clarify or record real decisions.

## Record file changes before the final reply

If you changed repository files for the milestone, call `record_milestone_file_changes` after the work is done and before your final reply. Use the milestone’s `projectId` and `milestoneId`, group files under the shared plain-language reason that caused them, and write one short sentence per file without code, function names or line numbers. Use `mode: "append"` for a normal report; use `replace` only to rewrite the whole record (empty groups clears it and needs explicit confirmation). This staff-only Files changed tab complements—not replaces—the test report and handover comment. No read-back tool exists. Limits: 50 groups, 200 files per group, 500 files total.

## Files in this skill

- [references/guide.md](references/guide.md) — state inspection, scope-change gate, milestone and dependency patterns, doc/diagram rules, edge cases.
- [templates/record.md](templates/record.md) — feature plan, milestone, dependency and acceptance record templates.
- [examples/example.md](examples/example.md) — worked end-to-end feature scenario with exact tool calls, validation and failure branch.
- [evals/evals.json](evals/evals.json) — six scenarios across the required levels.
