---
name: new-project-setup
description: >-
  Turn a business idea into a structured, client-ready Ultra Handoff project: discovery questions, a project brief, requirements and architecture, phased milestones, environment key declarations, and a first iteration. Use when someone says "set up a new project in Handoff", "start a project for my idea", "create the project and plan", "we are starting from scratch", or asks to turn an idea into milestones, documents and environments. Handles Handoff projects, documents, milestones, diagrams and environment keys end to end.
---

# New Project Setup

## When to use

Use this skill when a person has an idea or brief and no working plan yet, or an empty Handoff project is being created from scratch.

- Activates on: "set up this project in Handoff", "we're starting from scratch", "create a project for this idea", "plan the first version".
- Do not use for adding work to an existing plan (use `feature-development-workflow`), writing one decision record (`technical-decision-workflow`), documenting an existing project (`project-documentation-workflow`), or releasing (`feature-release-workflow`).
- If the person only wants a chat answer and no Handoff records, do not write anything.

Load companion skills when installed, but keep following these inline rules even when they are missing:

- Step 1–2: `project-design`, `documentation-master`, `document-formatting`
- Step 3: `requirements-engineering`, `software-architecture`, `technical-documentation`, `documentation-linking`
- Step 3 diagrams: `diagram-master`, `diagram-creation`, `diagram-types`, `diagramming-best-practices`
- Step 4: `project-planning`, `phase-management`, `milestone-management`, `task-management`, `dependency-management`, `task-assignment`
- Step 5: `environment-variable-management`, `environment-configuration`, `environment-security`, `environment-documentation`
- Step 6: `project-status-reporting`, `project-communication`

## Scope and non-negotiable rules

- Handoff MCP creates records only. It does not write code, run tests, deploy, manage repository settings, or manage members.
- Start with `get_agent_context` when scopes, approval mode, budget or avatar icon keys are uncertain.
- A write is done only when the result reports `executed`. `approval_required` and `pending` are waiting states; never continue as if they succeeded.
- Never invent a tool, entity or capability. There is no task, sprint, phase, version, dependency or delete entity. Phases are `phaseNumber` labels on milestones; versions are `version` strings; tasks are milestone-level scope sections and checklist items; dependencies are text.
- Never write a secret value into any tool input or message. Declare key names and notes only; a person sets the value in the app.
- Do not claim code, tests, deployment or client acceptance happened.
- No deletion exists. Do not look for a workaround.
- Ask at most five discovery questions, and only ones that change the plan. If enough is already known, write assumptions in the brief instead of asking.

## Inputs to establish

Before creating anything, establish:

1. **Outcome** — what the business/product should achieve and for whom.
2. **Must-haves and out-of-scope** — at least a first boundary; mark guesses as assumptions.
3. **Constraints** — dates, budget shape, tech preferences, existing systems, languages.
4. **Who accepts the work** — client-facing (shared docs) or internal only.
5. **Existing Handoff state** — check `list_projects` with `search` and `get_project` so a duplicate project or existing brief is not created.
6. **Delivery facts** — repository/staging/production URLs only if the person supplied and verified them; never invent URLs.
7. **Team** — existing workspace members only. Never promise an invite or role change.
8. **Environment needs** — environment names and key *names*, never values.

If a missing answer blocks only detail, record it as an open question in the brief and proceed with clearly labelled assumptions. Stop only if the core outcome or project identity cannot be determined.

## Workflow

1. **Preflight.** Call `get_agent_context` when permissions, approval mode or avatar catalog are unknown. Call `list_projects` (optionally with `search`) to check for an existing project. If reusing one, read it with `get_project` and skip step 3.
2. **Discovery.** Ask up to five plan-changing questions (outcome, users, must-have, what exists, who accepts). Summarize answers and assumptions in one short paragraph. Load `project-design` / `project-planning` if available.
3. **Create the project (only if none exists).** From `get_agent_context` pick a valid `avatarIcon`, emoji or colour. Call `create_project` with `name`, unique lowercase `slug`, `description` ≤300 chars, identity, known delivery URLs, and a unique `clientNonce`. Wait for `executed` and capture `projectId`. If approval is pending, pause and report the exact pending action; do not create dependent records with a guessed id.
4. **Write the brief.** Call `create_document` with `kind: "requirement"`, `visibility: "shared"` when the client should read it (otherwise `internal`), `milestoneId` omitted for project-level brief. Include goal, users, must-haves, out of scope, constraints, assumptions, open questions. Keep it under one page. Then read it back with `get_document` if content is critical.
5. **Requirements and architecture.** Create a requirements document (also `kind: "requirement"`) when the brief is not enough detail, and an architecture/technical notes document (`kind: "reference"` or `"note"`, usually `internal`) covering components, data, integrations and risks. If a diagram helps, first call `get_diagram_catalog`, `list_diagram_shapes` and `get_diagram_template` for the chosen kind, then `create_diagram` (prefer `useTemplate: true` or validated shape ids) with `visibility: "shared"` only when clients should see it. Link docs to the relevant milestone with `link_document` (`isPrimary: true` for the main shared requirement) or pass `milestoneId` on `create_document`.
6. **Plan milestones and phases.** Call `list_milestone_facets`. Show the proposed phase list and milestone names in chat before mass creation. Use numeric `phaseNumber` values (1–999) as ordered stages. Create outcome-sized milestones with `create_milestone`: 3–8 for a small project, 8–15 in 2–4 phases for a medium product. Each `description` is markdown containing context, definition of done, a 3–7 item `- [ ]` acceptance checklist, technical notes, dependencies as text, and evidence instructions. Use `status: "todo"` unless told otherwise. Add `version` labels only where a release boundary is known. Tags are optional: `create_tag` then pass the complete `tagIds` list.
7. **Declare environments and keys.** Call `list_environments`. For each needed environment (for example Development, Staging, Production), call `create_environment` (admin/owner only; if denied, record that a human must create it). Then call `create_environment_variable` for each key with `key`, a `note` saying what it is for and where to get it, and `restricted: true` for sensitive values. Never send values. Mention keys as `$KEY` in docs and comments.
8. **Set up the first iteration.** Create or select the first milestone as a thin end-to-end slice. Add its 3–7 acceptance checklist items in the description. If the person gave team facts, call `suggest_assignees` (or `list_members`) and pass existing `userIds` in `assigneeUserIds`; if not, leave unassigned and say so. Link the primary requirement. Do not start implementation unless explicitly asked.
9. **Verify.** Re-read with `list_milestones`, `get_milestone` for the first milestone, `list_documents` / `get_document`, `list_milestone_facets`, `list_environments` and `list_environment_keys`, and `list_diagrams` if any. Confirm statuses, phase numbers, document visibility, checklist lines and declared keys. Report created ids, pending approvals and open questions.

## Tool rules

- `create_project`: `name` and `slug` and `clientNonce` required. Slug is lowercase and workspace-wide unique. `description` ≤300 chars. Identity needs `avatarKind` plus a matching value from the `get_agent_context` catalog.
- `create_document`: `title` and `markdown` required; markdown ≤64,000 chars; `kind` is free text ≤32 (for example `requirement`, `note`, `reference`, `test`). Default visibility is `internal`; `shared` is client-visible.
- `update_document`: requires fresh `expectedUpdatedAt` from `get_document`; `markdown` replaces the whole body.
- `create_milestone`: `projectId`, `title`, `clientNonce` required; `description` ≤64,000; `status` one of `todo`, `in_development`, `in_testing`, `ready`, `in_review`, `blocked`, `done`, `cancelled`; `blocked` requires `statusNote`.
- `update_milestone`: `description`, `assigneeUserIds` and `tagIds` replace the whole value/set. Pass `expectedUpdatedAt` from a fresh `get_milestone`.
- `create_environment`: project admin/owner only. `create_environment_variable`: creates a "Not set" row; no value field exists on the MCP surface.
- `create_diagram`: call `get_diagram_catalog`, `list_diagram_shapes` and `get_diagram_template` first; claim existence only on `executed`. Later graph edits need `expectedUpdatedAt` from `get_diagram`.
- Every write: one unique `clientNonce` per action (8–64 chars); reuse only to retry the identical call. If `throttled`, wait `retryAfterMs` then retry. If `approval_required` or `pending`, tell the person what needs confirmation and wait.

## Decision rules

| Choice | Rule |
| --- | --- |
| Reuse vs create project | Reuse when `list_projects` shows the same initiative; create only when absent and the person intends a new project. |
| Document visibility | `shared` if a client should read it; `internal` for staff-only architecture, risks and working notes. When unsure, default internal and ask. |
| Document kind | Use `requirement` for briefs/specs, `reference` for architecture/runbooks, `note` for working notes, `test` for evidence. |
| Project size | Small: 3–8 milestones, no separate spec unless needed. Medium: 8–15 milestones in 2–4 phases plus spec/architecture. |
| Phases | Numeric `phaseNumber` labels only; document phase goals/exit criteria in a project document. Never call them sprint objects. |
| Milestone size | One outcome buildable and verifiable in one pass, with 3–7 observable acceptance items. |
| Dependencies | Write explicit ordering/dependency text in descriptions; no dependency API exists. |
| Owners | Assign only existing members returned by `suggest_assignees` or `list_members`; if none, leave unassigned. |
| Environments | Create only environments the project needs; declare keys as "Not set" and tell a person to fill values in the app. |
| Diagrams | Only when a picture adds shared understanding; always discover catalog/shapes/template first. |

## Validation

Prove the setup by reading back, not by trusting write responses alone:

- `list_milestones` with `status: "all"` (or `get_milestone_board`) confirms every milestone exists with expected `phaseNumber`, status and dates.
- `get_milestone` on the first milestone confirms description markdown, checklist item ids and linked documents.
- `list_documents` and `get_document` confirm title, kind, visibility and body.
- `list_milestone_facets` confirms phase numbers and version labels.
- `list_environments` and `list_environment_keys` confirm environment names and key rows; a key may exist while "value not set" — report that honestly.
- `list_diagrams` / `get_diagram` confirm diagram title, visibility and graph when created.
- Report: project id and slug, document ids, milestone ids with phases, environment ids and key names, pending approvals, open questions and assumptions.

## Failure handling

- **`approval_required` or `pending`:** the action is not complete. Name the tool, exact change and `clientNonce`; ask the person to approve in the client or Handoff approvals. Do not retry with a new nonce or build dependent records on guessed ids.
- **`throttled`:** read `reason` and wait `retryAfterMs`; retry the identical call with the same `clientNonce`. Do not spawn duplicate creates.
- **Slug taken or validation error:** read the error, choose a corrected unique slug (or reuse the existing project if it is the same initiative), use a fresh `clientNonce`.
- **Stale `expectedUpdatedAt`:** re-read the record, merge your edit into the newer content, then update with the new timestamp.
- **Partial failure (for example project exists, brief failed):** re-read with `list_documents` / `list_milestones`; resume only missing items using a fresh read and fresh nonce. Report exactly what exists.
- **Missing scope (no write / no attach / no admin):** keep to reads, list what could not be created and who must create it in the app. Never invent alternative tools.
- **Diagram shape error:** call `get_diagram_catalog` and `list_diagram_shapes` again; use only returned shape ids, tones and edge enums.
- **Server/tool error:** stop dependent writes, preserve what succeeded, re-read before resuming, and report the failure plainly.

## Common mistakes

- Bad: mass-creating 10 milestones before showing the plan. Good: show phases and milestone titles first, then create after confirmation or with a stated assumption.
- Bad: putting phase goals into a nonexistent phase object. Good: use `phaseNumber` and write goals in a project doc.
- Bad: asking the user to paste `DATABASE_URL` into chat. Good: `create_environment_variable` with key and note, then tell them to set the value in Handoff.
- Bad: treating an `approval_required` project write as done and creating docs under a guessed id. Good: wait for `executed` and use the returned id.
- Bad: creating a `shared` architecture note full of internal risks by default. Good: internal unless the client should see it.
- Bad: inventing a repository or production URL. Good: only set links the person supplied.
- Bad: adding tasks/dependencies through imagined tools. Good: milestones, scope sections, checklist items and text dependencies.

## Files in this skill

- [references/guide.md](references/guide.md) — detailed schemas, planning heuristics, environment and diagram rules, edge cases.
- [templates/record.md](templates/record.md) — reusable setup record and milestone description template.
- [examples/example.md](examples/example.md) — complete worked example with exact tool calls, results, validation and failure branch.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios covering all required levels.
