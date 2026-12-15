# Feature development workflow — detailed guide

## 1. Inspect before shaping

Mandatory reads before proposing records:

1. `get_agent_context` when scopes/approval mode are uncertain.
2. `list_projects` (with `search` if needed) → `get_project` for the target; confirm read/write capability.
3. `list_milestones` with `status: "all"`, paging with `page`/`pageSize` (page size 10–50). Scan titles, short references, phases, versions, statuses, lock state.
4. `list_milestone_facets` to learn existing `phaseNumbers`, `versions`, and tag ids. Use these rather than inventing labels.
5. `search` or `list_documents` with a feature keyword, then `get_document` for overlapping specs.
6. `list_diagrams` with a search term if architecture visuals likely exist.
7. `get_milestone` for any candidate milestone you may update (capture `updatedAt`, checklist ids, lock state, linked docs).

Summarize findings: existing feature coverage, candidate phase, related docs/diagrams, and any overlap. If the feature already exists, refine rather than duplicate.

## 2. Classify the request

| Situation | Route |
| --- | --- |
| New outcome not covered by an existing milestone | Requirements doc → new milestone(s). |
| Detail inside an unfinalized, unlocked milestone that matches its agreed outcome | Update description (full markdown) or add scope section/checklist lines. |
| Change to agreed, locked or accepted scope, dates or deliverable | Change request first. |
| Bug/unexpected behaviour | Use bug investigation workflow, not new feature planning. |
| Pure documentation or diagram update | Use documentation workflow. |

### Change-request gate

1. Read existing change requests with `list_change_requests` (`projectId`, `milestoneId`).
2. If none covers the request, `create_change_request` with:
   - `title` (1–200 chars);
   - `markdown`: what changes, why, impact on Scope/Schedule/Other milestones/Risks, proposed approach, alternative if declined, and a clear ask.
3. Wait for the formal decision: a person calls or confirms via the client so `decide_change_request` returns `status: "executed"`. Notify via `create_comment` if useful; never invent approval.
4. On `accept`, proceed to update records. On `decline`, do not add the scope; state the alternative path.
5. To pull back your own open request, `withdraw_change_request` with optional note. History remains. Edit open requests with `update_change_request`, not delete.

## 3. Requirements document

Use `kind: "requirement"`, title like `Feature spec — <name>`, and visibility:

- `internal` by default for staff working notes;
- `shared` when the client should read or approve it.

Suggested body:

```markdown
# <Feature name>

## Problem and outcome
...

## Users and scenarios
...

## Requirements
1. ...
2. ...

## Acceptance criteria
- A user can ...
- When ... then ...

## Non-functional requirements
Performance, security, accessibility, data retention, compatibility.

## API / data changes
Endpoints, schemas, migrations, or "none".

## Out of scope
...

## Dependencies and assumptions
...

## Open questions
...
```

Limits: markdown ≤64,000 chars, `kind` ≤32 chars free text. `update_document` replaces the complete markdown; fetch with `get_document`, merge, then pass `expectedUpdatedAt`. Never write secrets; use `$KEY`.

## 4. Architecture, API, data and diagrams

Add a design document only when the feature has non-obvious architecture, API, schema or security implications:

- `kind: "reference"` or `"note"`, usually `internal`.
- Content: changed components, contracts, sequence of calls, data model changes, migration/rollback, security considerations, risks.
- Link to milestone later (`link_document`, `isPrimary` only for a shared governing requirement).

Diagram discovery is mandatory every time before creating or editing:

1. `get_diagram_catalog` — kinds (`blank`, `flowchart`, `erd`, `use_case`, `class`, `state`, `sequence`, `architecture`, `mindmap`, `wireframe`), tones, icons, edge enums, routing, layout directions, graph limits.
2. `list_diagram_shapes` — real shape ids; filter by `group` or `search`.
3. `get_diagram_template` — canonical example for the kind.

Then:

- New diagram: `create_diagram` with title, kind, visibility, verified nodes/edges or `useTemplate: true`, optional `autoLayout`.
- Small change: `get_diagram` → `edit_diagram` with add/update/remove operations and `expectedUpdatedAt`. Data merges by default; use `dataMode: "replace"` or `unsetDataKeys` deliberately.
- Whole replacement only when truly rebuilding: `set_diagram_graph` removes omitted nodes/edges — destructive inside the diagram.
- Layout: `layout_diagram` with direction and optional spacing; pass `expectedUpdatedAt`; overwrites positions.
- Visibility: `internal` unless clients should see it. No export tool exists.

Skip diagrams for trivial changes; do not force them.

## 5. Milestones, phases and "tasks"

There are no task, sprint, phase or version entities. Map concepts:

| Concept | Handoff representation |
| --- | --- |
| Ordered stage / sprint-like grouping | `phaseNumber` integer 1–999 on milestones; document goals in a project note. |
| Release label | `version` string ≤64 on milestones; no lifecycle object. |
| Work item / task / subtask | Milestone description sections + `- [ ]` checklist items (tracked ids) or scope entries. |
| Dependency | Explicit text in description (`## Dependencies`), verified by reads. |
| Assignee | Existing member user id on the milestone (`assigneeUserIds`); not per checklist item. |

### Milestone creation

`create_milestone` fields: `projectId`, `title` (1–200), `description` (markdown ≤64k), optional `status`, `statusNote` (required for `blocked`), `startDate`/`dueDate` (`YYYY-MM-DD`), `estimateMinutes`, `assigneeUserIds`, `phaseNumber`, `version`, `tagIds`, required `clientNonce`.

Description template:

```markdown
## Outcome
One user-visible result.

## Context
Why, links to docs/diagrams.

## Definition of done
...

## Acceptance criteria
- [ ] Observable criterion 1
- [ ] Observable criterion 2
- [ ] Observable criterion 3

## Technical notes
Likely modules/files, API/data changes, env keys as $KEY, commands to verify.

## Dependencies
- Needs milestone `mil_...` first.
- External: ...

## Evidence
What proves each criterion.
```

Keep 3–7 acceptance items per milestone. If an update is needed, always call `get_milestone` first, then `update_milestone` with `expectedUpdatedAt` and the **full** description because `description` replaces the body. `assigneeUserIds` and `tagIds` replace their whole sets too.

Scope entries: `create_scope_entry` / `update_scope_entry` are client-visible named sections. Use them for agreed scope detail, not new unapproved scope. There is no delete-scope tool.

Checklist: ids come from `get_milestone` (`checklist` array). `toggle_checklist` needs `itemId` and `checked`; ticking works while locked and should only follow evidence.

Locking: `lock_milestone` / `unlock_milestone` are owner/admin only; lock freezes scope/description changes. Do not unlock on your own.

## 6. Dependencies, dates and assignment

- Dependencies are text. Make them concrete and directional. Do not claim the board blocks out-of-order work.
- Dates and estimates: only when supplied or approved. Do not fabricate.
- Assignment: `suggest_assignees` with `skills` / `text`, or `list_members` with `search`. Members' skills may be hidden; results exclude emails, contact links and rates. Pass complete `assigneeUserIds`. No invites/removals/role changes — a workspace admin must do that in the app.
- Tags: existing ids from `list_milestone_facets`; new tags via `create_tag` only if needed; `tagIds` replaces the full set; no tag delete.

## 7. Implementation notes and evidence (external work)

MCP cannot touch code, Git, CI, tests or deployments. Allowed honest records:

- Milestone comment via `create_comment` (client-visible; markdown up to 64k; replies use `parentId` of the root comment). Edit own comment with `update_comment`; no delete.
- Progress note document (`kind: "note"`) or test evidence document (`kind: "test"`), linked with `link_document`.
- Status updates like `in_development`, `in_testing`, `ready`, `blocked` (with `statusNote`), `done` only after recorded authorization.

Never state "tests pass", "deployed" or "commit pushed" unless done externally and reported to you with concrete details (command, result, commit/link). Attribute it: "Recorded from your run: `pnpm test` — 42 passed."

Environment keys during implementation: `list_environments`, `list_environment_keys`. If a required key is missing, create the environment if needed (`create_environment`, admin/owner only) and `create_environment_variable` with `key`, `note`, `restricted`; then tell a person to set the value in the app. Never accept a secret in chat.

## 8. Completion and verification

- `ready` is appropriate once the work is verified; `done` only after acceptance is recorded and the person authorized it.
- Required reads after writes:
  - `get_milestone` for updated milestone (status, checklist ids/checked state, links);
  - `list_milestones` filtered by `phaseNumbers` / `versions` / `search`;
  - `list_documents` + `get_document`;
  - `list_diagrams` + `get_diagram` (page nodes/edges with offsets if needed).
- Report external work not done by MCP and any pending approvals.

## 9. Edge cases

- **Milestone locked:** `update_milestone` scope/description changes may be refused. Use comment/change request or ask owner to unlock.
- **Same title milestone exists:** read it first; update or add checklist lines if appropriate instead of duplicating.
- **Partial batch:** each write is individual; after failure re-read collections and resume missing items only.
- **Stale documents/milestones/diagrams:** re-read and merge; never overwrite a newer human edit.
- **No write scope:** produce the proposed content in chat and list what a person with write access must apply; use reads only.
