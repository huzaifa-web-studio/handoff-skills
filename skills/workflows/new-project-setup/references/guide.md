# New project setup — detailed guide

## 1. Preflight and capability check

Call `get_agent_context` when any of these are unknown:

- which scopes are granted (`read`, `write`, `attach`, `approve`);
- whether planning-mode writes run immediately or need approval;
- the daily budget/usage;
- valid avatar identity values (`catalog.avatarIcons`, emoji rules, colour format).

If `get_agent_context` is unavailable, tell the person to connect the Ultra Handoff MCP server. Do not pretend to use Handoff.

Check for an existing project first:

```json
{ "search": "barber", "limit": 20 }
```

If a project already exists, read it with `get_project`. Do not create a duplicate. If it exists but has no brief, continue from the brief step.

## 2. Discovery questions

Ask at most five questions. Good questions change the plan:

1. What outcome does the business need, and who uses it?
2. What are the three to five must-have capabilities for the first release?
3. What already exists (systems, accounts, content, code)?
4. Are there fixed dates, compliance or technology constraints?
5. Should the client see the brief/requirements, or are these internal?

If the person already answered a question, do not re-ask it. Record unanswered items as **Open questions** and write reasonable **Assumptions** into the brief, clearly labelled.

## 3. Project identity and links

`create_project` fields:

| Field | Rule |
| --- | --- |
| `name` | 1–200 chars. |
| `slug` | 1–80 chars, lowercase URL segment, workspace-unique. |
| `description` | ≤300 chars; short summary of the product and audience. |
| `avatarKind` | `image`, `icon`, or `emoji`. |
| `avatarIcon` / `avatarEmoji` / `avatarColor` | Matching identity value; icon keys must come from the runtime catalog. |
| `logo` | Only a URL returned by `upload_attachment` with `surface: "project"`. |
| `repositoryUrl`, `developmentUrl`, `stagingUrl`, `productionUrl` | Absolute http/https URLs the person supplied. Never invent them. |
| `clientNonce` | Required, unique per action. |

Archive (`archive_project`) is not part of setup. Updating links later uses `update_project` with a fresh nonce; clearing a logo uses an empty string, clearing icon/emoji/colour uses `null`.

## 4. Document plan

A small setup usually needs:

| Document | Kind | Visibility | Contents |
| --- | --- | --- | --- |
| Project brief | `requirement` | `shared` if client-facing | Outcome, users, must-haves, out of scope, constraints, assumptions, open questions. |
| Requirements / spec | `requirement` | `shared` if agreed with client | User stories or numbered requirements, acceptance criteria, non-functional needs. |
| Architecture / technical notes | `reference` or `note` | `internal` by default | Components, data flow, integrations, security, risks. |
| Environment matrix | `reference` | `internal` | Environments, key names, `$KEY` placeholders, where values are set. |
| Phase notes (optional) | `note` | `internal` | Goals and exit criteria for each `phaseNumber`. |

Rules:

- Markdown is limited to 64,000 chars per document. Split rather than truncate.
- `update_document` replaces the entire body; always pass `expectedUpdatedAt` from a fresh `get_document`.
- Link the brief/spec to milestones with `link_document`; use `isPrimary: true` only on the shared requirement that governs that milestone. Unlink with `unlink_document` when a link is wrong (the document stays).
- Documents cannot be deleted, moved or organised in folders. Use clear titles and kinds instead.
- Never write secret values in a document. Use `$KEY` for environment chips.

### Supported markdown

Use headings, paragraphs, bold/italic/strikethrough, inline code, links, ordered/unordered/task lists, blockquotes, fenced code, tables, horizontal rules, images on their own line, file links (`[name](file:url)`), mentions (`@[Name](user:<id>)`), and `$KEY` chips. Checklist lines `- [ ]` are only tracked inside milestone descriptions, not documents.

## 5. Milestone and phase planning

- Phases are integers 1–999 stored on milestones. There is no phase entity, name, goal, status or date range. Document the meaning of each phase in a project note.
- Versions are strings ≤64 on milestones. No version lifecycle entity exists; never claim a release shipped based on a label.
- A milestone is the unit of planned work. There are no separate task/subtask entities. Put finite steps as a `## Scope` list or `- [ ]` checklist lines inside the milestone description.
- Dependencies have no structured API. Write them in text, for example:

```markdown
## Dependencies
- Requires milestone "Public site shell" to be accepted first.
- External: SMS provider account approval; blocks notification work.
```

- Each milestone description template:

```markdown
## Outcome
...one sentence...

## Context
...why this matters...

## Definition of done
...observable end state...

## Acceptance criteria
- [ ] Criterion one
- [ ] Criterion two
- [ ] Criterion three

## Technical notes
Likely files, commands, data, environment `$KEY` references.

## Dependencies
Text ordering and external blockers.

## Evidence
Commands/checks that prove completion.
```

Sizing guidance:

| Project size | Milestones | Phases | Extra docs |
| --- | --- | --- | --- |
| Small (days to a week) | 3–8 | 1–2 | Brief only |
| Medium (multi-week product) | 8–15 | 2–4 | Brief, spec, architecture, env matrix |
| Large/uncertain | Discovery milestone first, then 8–15 per phase | 3+ | Brief, spec, architecture, risk register |

Do not create one milestone per file, endpoint or component. Merge milestones that always ship together.

## 6. Tags, assignees and dates

- Tags: `list_milestone_facets` shows existing tags with ids. If a new tag is truly needed, `create_tag` (name ≤40, optional hex colour), then pass the **complete** `tagIds` array on the milestone. Tag deletion is unavailable.
- Assignees: call `suggest_assignees` with `skills` and/or `text`, or `list_members`. Use only returned user ids. There is no invite, removal or role-change tool. `assigneeUserIds` replaces the whole set on update.
- Dates: `YYYY-MM-DD`. Only set dates the person gave or approved. Never invent deadlines or estimates; `estimateMinutes` must be a real agreed estimate.
- `blocked` status requires `statusNote`.

## 7. Environments and keys

Flow:

1. `list_environments` — avoid duplicates.
2. `create_environment` — `name`, optional `description`, `position` (0–99). Requires project admin/owner. If approval is required, wait for `executed`.
3. `create_environment_variable` — `key`, `note` (what it is for and where to get it), `restricted` true for secrets. The row shows as "Not set".
4. Read back with `list_environment_keys` and report which keys are set vs not set.
5. Tell a person to enter the values in the Handoff app. Never ask for the value in chat, never claim a value exists because the key does.

Limits: no tool reveals, sets, updates, rotates or deletes values; no tool deletes or edits an environment. Do not simulate these with unrelated writes.

## 8. Diagrams during setup

Mandatory before creating or editing any diagram:

1. `get_diagram_catalog` — kinds, tones, icon keys, edge enums, layout directions, graph limits.
2. `list_diagram_shapes` — actual shape ids and default node data.
3. `get_diagram_template` with the chosen `kind` — canonical graph reference.

Then `create_diagram`. Safe first version: pass `useTemplate: true` with title, kind and visibility, or pass nodes/edges built only from verified shape ids. `set_diagram_graph` is destructive within the diagram (removes omitted nodes/edges) — prefer `edit_diagram` for changes. Use `expectedUpdatedAt` from `get_diagram` on later graph/metadata/layout writes. No export tool exists; never promise PNG/SVG/PDF export.

## 9. Partial failures and approvals

- If a write returns `approval_required`/`pending`, report exactly what awaits approval. Do not reuse its nonce for a different action.
- If `throttled`, wait `retryAfterMs`, then retry the identical call with the same nonce.
- If a batch partially succeeds, re-read each collection before resuming. Example: project created, brief failed. Resume with `create_document` only; do not call `create_project` again.
- If membership/environment admin rights are missing, report the gap and continue with readable/creatable items. Do not attempt role changes.
