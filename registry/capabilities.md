# Ultra Handoff capability map

Verified against `ultra-handoff` commit `1c2a4cf` on 2026-12-15. This map connects product features to the MCP tools that actually implement them. A feature name in the web UI is not evidence of MCP support.

## Projects

| Feature | Tools | Key inputs / outputs | Limits and related features |
|---|---|---|---|
| Find projects | `list_projects`, `get_project` | `search`, `limit`; returns allowed projects with the caller's role and capabilities | Only projects the person sees and whose agent access allows this connection are returned. |
| Create project | `create_project` | `name`, `slug`, optional description, links and identity; returns `projectId` | Workspace-wide unique slug. Identity icon keys come from `catalog.avatarIcons` in `get_agent_context`. |
| Update identity / links | `update_project` | Partial fields; empty `logo` clears, `null` clears icon/emoji/color | No delete. |
| Archive / restore | `archive_project`, `unarchive_project` | `projectId` | Archive is read-only and leaves the active list. |

## Milestones, scope and checklist

| Feature | Tools | Key inputs / outputs | Limits and related features |
|---|---|---|---|
| List / filter | `list_milestones`, `get_milestone_board`, `list_milestone_facets` | Status, search, mine, assignees, due, locked, phase numbers, versions, tags, sort/page | Facets are the source for existing phase numbers, versions and tag ids. |
| Read one | `get_milestone` | `projectId`, `milestoneId`; returns description text, links, scope entries, checklist ids, phase summary, `updatedAt` | Read before update; capture `updatedAt`. |
| Create | `create_milestone` | Title, markdown description, status, dates, estimate, assignees, phase number, version, tags, `statusNote` | `blocked` needs a note in the API. There is no task entity: a milestone is the unit of planned work. |
| Update | `update_milestone` | Partial fields incl. status, dates, estimate, assignee/tag sets, branch, phase number, version, `expectedUpdatedAt` | `assigneeUserIds` and `tagIds` replace the whole set. `description` replaces the whole body. Scope changes can require approval or fail while locked. |
| Named scope sections | `create_scope_entry`, `get_scope_entry`, `update_scope_entry` | `title`, markdown | Client-visible content. No delete. |
| Checklist | `toggle_checklist` | `itemId` from `get_milestone`, `checked` | Checklist items are written in the milestone description as markdown task-list lines. Ticking works while locked. |
| Lock / unlock | `lock_milestone`, `unlock_milestone` | Optional `reason` | Project owner/admin only. Lock stops scope/description changes. |
| Tags | `create_tag`, `list_milestone_facets`, `update_milestone` | Tag name/color; assign by complete `tagIds` | Tag deletion is unavailable. |
| Phases and versions | Milestone fields only | `phaseNumber` integer 1–999; `version` string ≤64 | **No phase or version entity tools.** They are labels/filters on milestones. |

## Documents

| Feature | Tools | Key inputs / outputs | Limits and related features |
|---|---|---|---|
| List / read | `list_documents`, `get_document` | Search/page; read returns plain body, kind, visibility, linked milestones | Client cannot read internal documents. |
| Create / update | `create_document`, `update_document` | Title, markdown ≤64,000 chars, kind, visibility, optional first milestone; `expectedUpdatedAt` on update | `kind` is free text ≤32 with known conventions such as `requirement`, `note`, `reference`, `test`. No delete. |
| Link / unlink | `link_document`, `unlink_document` | `documentId`, `milestoneId`, optional `isPrimary` | Unlink keeps the document. `isPrimary` marks a shared requirement. |
| Content conversion | All markdown write tools | Markdown converted server-side to Plate and sanitized | Verified block set is documented in `skills/documentation/document-formatting/references/supported-markdown.md`. |

## Diagrams

| Feature | Tools | Key inputs / outputs | Limits and related features |
|---|---|---|---|
| Discover | `get_diagram_catalog`, `get_diagram_template`, `list_diagram_shapes` | Kind, group/search/limit | Always discover before authoring; renderer shape ids are not guessed. |
| List / read | `list_diagrams`, `get_diagram` | Filters/page; read is paged by nodes and edges, supports id filters | Use returned `updatedAt` for optimistic concurrency. |
| Create / metadata | `create_diagram`, `update_diagram` | Title, kind, visibility, starter template or graph; metadata updates | Kinds: `blank`, `flowchart`, `erd`, `use_case`, `class`, `state`, `sequence`, `architecture`, `mindmap`, `wireframe`. Any shape may be used in any kind. |
| Replace / batch edit | `set_diagram_graph`, `edit_diagram` | Complete graph, or atomic add/update/remove of nodes/edges with data merge/replace | `set_diagram_graph` removes existing elements not in the new arrays. `edit_diagram` removes edges of removed nodes. |
| Layout | `layout_diagram` | Dagre direction LR/TB/RL/BT, spacing, optional node subset | Automatic layout overwrites selected node positions. |
| Archive / restore | `archive_diagram`, `restore_diagram` | `projectId`, `diagramId` | Owner/admin only. No delete. No image export tool. |

## Environments

| Feature | Tools | Key inputs / outputs | Limits and related features |
|---|---|---|---|
| List environments | `list_environments` | Name, id, variable count | Never returns values. |
| List variable keys | `list_environment_keys` | Search/limit; key name, note, restricted flag, whether set | Never returns values. |
| Create environment | `create_environment` | Name, description, position | Project admin/owner only. |
| Declare a variable | `create_environment_variable` | Key, note, restricted | Creates a "Not set" row. A person supplies the value in the app. |

No MCP tool reveals, sets, exports, updates or deletes values or variables, and none deletes an environment.

## Comments, messages and channels

| Feature | Tools | Key inputs / outputs | Limits and related features |
|---|---|---|---|
| Milestone comments | `list_comments`, `create_comment`, `update_comment` | Markdown, optional `parentId` for a reply to a root comment | Edit only your own comments. No delete. |
| Direct and channel conversations | `list_conversations`, `get_thread` | Cursor pagination (`before`, `after`, `around`) | `list_conversations` lists direct conversations with at least one message; channels are found through `search`. |
| Send messages | `send_message` | `conversationId`, markdown, optional `parentId` | Same write confirmation and idempotency rules as comments. No conversation creation except channels. |
| Channels | `create_channel` | Title, description, visibility, member ids, identity | No channel delete or participant-change tool. |
| Notifications | `list_notifications` | Cursor/limit | Read-only; no mark-read tool. |
| Mentions | Markdown convention | `@[Display Name](user:<id>)` | Resolve ids through `list_members`; never invent an id from a name. |

## Workspace discovery and time

| Feature | Tools | Key inputs / outputs | Limits and related features |
|---|---|---|---|
| Search | `search` | Query, types, limit | Searches people, projects, milestones, documents, comments, messages and channels. |
| Members | `list_members`, `suggest_assignees` | Search; skills/text/limit | No email/contact/rate data. `suggest_assignees` returns ranked ids and reasons. No invite or role-change tool. |
| Timers / time | `get_running_timers`, `list_time_entries`, `get_time_summary`, `get_milestone_time`, `get_project_time`, `start_timer`, `stop_timer`, `log_time`, `update_time_entry`, `heartbeat_timers` | Project/milestone targets, ISO instants, notes, billable | Agent timers need a heartbeat every 30–60 s or the sweeper stops them after five minutes. No delete, so correct with edits. |

## Content and attachments

| Feature | Tools | Notes |
|---|---|---|
| Upload | `upload_attachment`, `complete_upload`, `get_attachment` | Base64 input; images PNG/JPEG up to 5 MB; PDF/Office/text/ZIP up to 10 MB. Returned URL is embedded in markdown. |
| Markdown authoring | Content write tools | Headings, paragraphs, bold, italic, strikethrough, inline code, links, ordered/unordered/task lists, blockquotes, fenced code, tables, horizontal rules, images on their own line, file links, user mentions and `$KEY` chips. See the verified formatting reference. |

## Plans, change requests and commitments

| Feature | Tools | Notes |
|---|---|---|
| Change requests | `list_change_requests`, `get_change_request`, `create_change_request`, `update_change_request`, `withdraw_change_request` | Formal scope-change record with open/closed history. |
| Decide change request | `decide_change_request` | Commitment. Must return `executed`; never infer a decision. |
| Agent context | `get_agent_context` | Identity, scopes, per-group approval mode, budget/usage, avatar catalog. Call before acting when permissions or allowances are uncertain. |

## Cross-cutting use cases

- **Plan a project:** `get_agent_context` → `list_projects` / `get_project` → documents for brief and specification → milestones with phase numbers and versions → tags → assignees via `suggest_assignees` → verify via reads.
- **Run a feature:** read milestone and linked docs → comment decisions → update scope entries and checklist → status via `update_milestone` → attach reports as documents → communicate through messages/comments.
- **Handle a change:** search existing change requests → create one with impact → wait for `decide_change_request` to return executed → only then update scope.
- **Release:** milestone fields plus documentation, comments and optional diagram; deployment itself is outside the MCP tool surface.
- **Environment setup:** create environment → declare key names with notes → tell a person which values to set in the app; document placeholders only.

## Milestone file changes

| Feature | Tools | Key inputs / outputs | Limits and related features |
|---|---|---|---|
| Record staff-only file change report | `record_milestone_file_changes` | `projectId`, `milestoneId`, `groups[]` with `reason` and `files[]` (`path`, `changeType`, `summary`), `mode` (`append` default or `replace`), `clientNonce` | Writes the milestone's staff-only Files changed tab after work is done. Group by shared plain-language reason; never code, diffs, function names or line numbers. Max 50 groups, 200 files per group, 500 files total. `append` keeps earlier reports; `replace` rewrites the record and empty `groups` with `replace` clears it. No MCP read-back tool exists for this tab. |
