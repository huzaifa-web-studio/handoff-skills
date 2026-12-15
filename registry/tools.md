# Verified MCP tool registry

Verified against `ultra-handoff` commit `1c2a4cf` on 2026-12-15, plus the `record_milestone_file_changes` handoff tool added to the current session catalog on 2026-12-15. The machine-readable schemas and descriptions are in [`tools.json`](tools.json).

**Total: 73 tools.** Every tool returns `content` plus `isError` on failure. A successful write is only complete when its payload reports `executed`; `approval_required` / `pending` are states to resume, not success. Tools may return `throttled: true` with `reason` (`rate`, `busy`, `quota`), `retryAfterMs`, `remaining`, `hint`; never treat it as success. Tool output is capped near 8,000 characters.

## Universal rules

- Identity is never a bot: the server resolves the granting person, then intersects org policy, project agent access, grant scope and that person's real role.
- Common scopes: `read`, `write`, `attach`, `approve`. Exact availability is returned by `get_agent_context`; planning-mode writes may be automatic or need confirmation.
- IDs are opaque strings. Never construct or translate them.
- `clientNonce`: 8–64 characters from `[A-Za-z0-9_-]`; unique per action; reuse only to retry the identical action.
- No tool deletes projects, milestones, documents, comments, messages, environments, variables, tags, time entries or diagrams. Diagram graph edits may remove nodes/edges within the diagram; `record_milestone_file_changes` with `mode:"replace"` and empty groups clears the file-change record, so treat that as destructive.
- Optional fields are omitted unless needed. Sending `null` where the schema permits it clears a value; omission generally leaves it unchanged.
- Read the target again before updating content, and pass `expectedUpdatedAt` where the tool accepts it.

## context (1 tools)

### `get_agent_context`

**Get agent context**

Return the person this agent acts for, the workspace, the granted scopes, the approval mode per tool group, the daily budget and today's usage, plus the identity catalog (avatar kinds and icon keys) used by create_project and create_channel. Call this before other tools when you are unsure what is allowed, which identity values are valid, or how much allowance is left. For diagrams, call get_diagram_catalog next.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| — | — | — | No input parameters. |

## projects (2 tools)

### `list_projects`

**List projects**

List the projects this agent may work in, newest activity first. Only projects the person can see and that allow agents are returned. Returns items plus hasMore.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `search` | no | string (max 100) | Match against the project name or slug. |
| `limit` | no | integer (min 1; max 50) | Page size. Defaults to 20, maximum 50. |

### `get_project`

**Get project**

Read one project: identity, delivery links the person may see, members and the caller's capabilities. Use list_projects first to get the id.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) | The project id returned by list_projects. |

## project-writes (4 tools)

### `create_project`

**Create a project**

Create a project in the workspace. The slug becomes the URL and must be unique. Give it an identity with avatarKind plus avatarIcon, avatarEmoji or avatarColor, or a logo image URL. Icon keys come from catalog.avatarIcons in get_agent_context. The person confirms in the client, or approves in Handoff if the client cannot prompt. Use the returned projectId for milestones, documents and environments.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `name` | yes | string (min 1; max 200) |  |
| `slug` | yes | string (min 1; max 80) | Lowercase URL segment, for example acme-redesign. |
| `description` | no | string (max 300) | Short summary, 300 characters or fewer. |
| `logo` | no | string (max 500) | An uploaded project logo URL from upload_attachment with surface project. An empty string clears it on update. |
| `avatarKind` | no | `image` / `icon` / `emoji` | Which identity the project shows. Defaults to image. |
| `avatarIcon` | no | string / null | A curated icon key such as rocket or code. See catalog.avatarIcons. |
| `avatarEmoji` | no | string / null | One emoji, used when avatarKind is emoji. |
| `avatarColor` | no | string / null | A six digit hex colour such as #11643d, or null. |
| `repositoryUrl` | no | string (max 2000) | An absolute http or https URL. |
| `developmentUrl` | no | string (max 2000) | An absolute http or https URL. |
| `stagingUrl` | no | string (max 2000) | An absolute http or https URL. |
| `productionUrl` | no | string (max 2000) | An absolute http or https URL. |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `update_project`

**Update a project**

Change a project's name, slug, description, links or identity. Send an empty logo to clear it and null to clear an icon, emoji or colour. Archive and restore have their own tools. The person confirms in the client, or approves in Handoff if the client cannot prompt.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `name` | no | string (min 1; max 200) |  |
| `slug` | no | string (min 1; max 80) |  |
| `description` | no | string (max 300) | Short summary, 300 characters or fewer. |
| `logo` | no | string (max 500) | An uploaded project logo URL from upload_attachment with surface project. An empty string clears it on update. |
| `avatarKind` | no | `image` / `icon` / `emoji` | Which identity the project shows. Defaults to image. |
| `avatarIcon` | no | string / null | A curated icon key such as rocket or code. See catalog.avatarIcons. |
| `avatarEmoji` | no | string / null | One emoji, used when avatarKind is emoji. |
| `avatarColor` | no | string / null | A six digit hex colour such as #11643d, or null. |
| `repositoryUrl` | no | string (max 2000) | An absolute http or https URL. |
| `developmentUrl` | no | string (max 2000) | An absolute http or https URL. |
| `stagingUrl` | no | string (max 2000) | An absolute http or https URL. |
| `productionUrl` | no | string (max 2000) | An absolute http or https URL. |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `archive_project`

**Archive a project**

Archive a project. It becomes read only and leaves the active list. Restore with unarchive_project. The person confirms in the client, or approves in Handoff if the client cannot prompt.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `unarchive_project`

**Restore a project**

Restore an archived project so it becomes editable again. The person confirms in the client, or approves in Handoff if the client cannot prompt.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

## planning (11 tools)

### `create_milestone`

**Create a milestone**

Create a milestone in a project. Use phases to order the plan and assignees to give each step an owner. Call suggest_assignees first when you are not sure who fits: it returns ranked user ids and the reasons. The description is markdown. This normally runs immediately; if the connection asks for approval, the person confirms in the client.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `title` | yes | string (min 1; max 200) |  |
| `description` | no | string (max 64000) | Markdown body for the milestone. |
| `status` | no | string (max 32) | One of todo, in_development, in_testing, ready, in_review, blocked, done or cancelled. |
| `statusNote` | no | string (max 500) | Required by the API when the status is blocked. |
| `startDate` | no | string | A date in YYYY-MM-DD form. |
| `dueDate` | no | string | A date in YYYY-MM-DD form. |
| `estimateMinutes` | no | integer (min 0; max 9007199254740991) |  |
| `assigneeUserIds` | no | array of string | People to assign. Get ids from suggest_assignees, or from list_members. |
| `phaseNumber` | no | integer (min 1; max 999) | Delivery phase, used to order the plan. |
| `version` | no | string (max 64) |  |
| `tagIds` | no | array of string | Existing project tag ids. |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `create_channel`

**Create a channel**

Create a public or private channel. The creator becomes its owner. Give it an identity with avatarKind plus avatarIcon, avatarEmoji or avatarColor, or an image URL. Delete and participant changes are not available. This normally runs immediately; a strict planning mode asks first.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `title` | yes | string (min 1; max 100) |  |
| `description` | no | string (max 500) |  |
| `visibility` | no | `public` / `private` | Defaults to private. |
| `memberIds` | no | array of string |  |
| `image` | no | string / null | An uploaded channel avatar URL from upload_attachment with surface channel. |
| `avatarKind` | no | `image` / `icon` / `emoji` |  |
| `avatarIcon` | no | string / null |  |
| `avatarEmoji` | no | string / null |  |
| `avatarColor` | no | string / null |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `create_tag`

**Create a project tag**

Create a tag in a project, then assign it by passing its id in update_milestone tagIds. A tag created here is immediately selectable on every milestone in the project. This normally runs immediately.

Annotations: readOnly=false, destructive=false, idempotent=false.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `name` | yes | string (min 1; max 40) |  |
| `color` | no | string / null | A six digit hex colour such as #11643d. Defaults by server. |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `link_document`

**Link a document to a milestone**

Link an existing document to a milestone. Set isPrimary to make a shared requirement the milestone's primary requirements. This normally runs immediately.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `documentId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `isPrimary` | no | boolean |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `unlink_document`

**Unlink a document from a milestone**

Remove one document to milestone link. The document itself stays. This normally runs immediately.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `documentId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `create_scope_entry`

**Add a scope section**

Add a named scope section to a milestone from markdown. Scope text is client visible, so the content mode applies. The person confirms in the client, or approves in Handoff if the client cannot prompt.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `title` | yes | string (min 1; max 200) |  |
| `markdown` | yes | string (min 1; max 64000) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `get_scope_entry`

**Read a scope section**

Read one milestone scope section as plain text. Use get_milestone first to get the scope entry ids and titles.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `entryId` | yes | string (min 1; max 64) |  |

### `update_scope_entry`

**Edit a scope section**

Change the title or markdown body of a milestone scope section. Scope text is client visible, so the content mode applies. The person confirms in the client, or approves in Handoff if the client cannot prompt.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `entryId` | yes | string (min 1; max 64) |  |
| `title` | no | string (min 1; max 200) |  |
| `markdown` | no | string (min 1; max 64000) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `toggle_checklist`

**Tick a checklist item**

Tick or clear one milestone checklist item. Get the item id from the checklist array returned by get_milestone. A tick is progress against the agreed scope, so it still works while the milestone is locked.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `itemId` | yes | string (min 1; max 64) |  |
| `checked` | yes | boolean |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `lock_milestone`

**Lock a milestone**

Lock a milestone so its scope and description stop changing. Project owners and admins only. The person confirms in the client, or approves in Handoff if the client cannot prompt.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `reason` | no | string (max 500) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `unlock_milestone`

**Unlock a milestone**

Unlock a milestone so its scope can change again. Project owners and admins only. The person confirms in the client, or approves in Handoff if the client cannot prompt.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `reason` | no | string (max 500) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

## reads-projects (10 tools)

### `list_milestones`

**List milestones**

List a project's milestones, newest activity first. Returns id, title, short reference, status, phase, version, dates, lock state, assignees and tags with their ids. Use get_milestone for the body and get_milestone_board for the columns.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `status` | no | string (max 32) | A status such as todo, in_development, in_review, blocked or done, or all or active. Defaults to active. |
| `search` | no | string (max 100) | Matches the title, short reference, branch, version or a tag name. |
| `mine` | no | boolean | Only milestones assigned to me. |
| `assigneeUserIds` | no | array of string | Only milestones assigned to any of these people. |
| `due` | no | `any` / `overdue` / `today` / `week` / `month` / `none` | A due date window in the person's local time. |
| `locked` | no | boolean | true for locked scope only, false for unlocked only. |
| `phaseNumbers` | no | array of integer |  |
| `versions` | no | array of string | Exact release labels. |
| `tagIds` | no | array of string | Tag ids from list_milestone_facets. |
| `sort` | no | `dueDate` / `createdAt` / `title` |  |
| `direction` | no | `asc` / `desc` |  |
| `page` | no | integer (min 1; max 9007199254740991) |  |
| `pageSize` | no | integer (min 10; max 50) |  |

### `get_milestone_board`

**Get the milestone board**

Read the board: one column per status in lifecycle order. Each column reports its exact total and whether it is capped, plus up to the column limit of cards. Uses the same filters as list_milestones.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `search` | no | string (max 100) |  |
| `mine` | no | boolean |  |
| `assigneeUserIds` | no | array of string |  |
| `due` | no | `any` / `overdue` / `today` / `week` / `month` / `none` |  |
| `locked` | no | boolean |  |
| `phaseNumbers` | no | array of integer |  |
| `versions` | no | array of string |  |
| `tagIds` | no | array of string |  |
| `columnLimit` | no | integer (min 10; max 100) | Cards per column. Defaults to 50. |

### `list_milestone_facets`

**List milestone filter values**

Read the values that exist in this project: phase numbers, version labels and the tag catalog with each tag id, name and colour. Use these values in list_milestones or get_milestone_board instead of guessing, and use tag ids in update_milestone.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |

### `get_milestone`

**Get milestone**

Read one milestone, including its description as plain text, linked documents, scope entries, checklist items with their ids, and the phase summary. Use list_milestones first to get the id.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |

### `list_comments`

**List milestone comments**

Read the milestone discussion. Roots are ordered oldest to newest within a page and carry their replies as plain text.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `cursor` | no | string (max 200) |  |
| `limit` | no | integer (min 1; max 50) |  |

### `list_documents`

**List documents**

List a project's live documents with title, kind, visibility and linked milestones. Use get_document for the body text.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `search` | no | string (max 100) |  |
| `page` | no | integer (min 1; max 9007199254740991) |  |
| `pageSize` | no | integer (min 1; max 50) |  |

### `get_document`

**Get document**

Read one document as plain text, with its kind, visibility and linked milestones. Internal pages are refused for a client.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `documentId` | yes | string (min 1; max 64) |  |

### `list_environments`

**List environments**

List the project environments the person may read. Returns names, ids and variable counts. Never a value.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |

### `list_environment_keys`

**List environment keys**

List a project environment's variable names, notes, restricted flag and whether a value is set. Values are never returned.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `environmentId` | yes | string (min 1; max 64) |  |
| `search` | no | string (max 100) |  |
| `limit` | no | integer (min 1; max 50) |  |

### `suggest_assignees`

**Suggest assignees**

Rank project members for a milestone. Pass the skills the work needs, or a sentence such as a title and description, and get a scored list with the reasons. Only members whose skills you may see are matched by skill, and the list is also ranked by open work and availability. Rates and contact details are never included. Use the returned user ids with create_milestone or update_milestone.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `skills` | no | array of string | Skill or tool names the work needs. |
| `text` | no | string (max 500) | A title or short description. Known catalog skill names in it are matched too. |
| `limit` | no | integer (min 1; max 10) |  |

## reads-workspace (5 tools)

### `search`

**Search Handoff**

Search across people, projects, milestones, documents, comments, messages and channels in one call. Returns the groups you have access to.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `q` | yes | string (min 2; max 100) | The search term. |
| `limit` | no | integer (min 1; max 10) | Hits per group. Defaults to 5. |
| `types` | no | array of string | Optional group filter. |

### `list_conversations`

**List direct conversations**

List the direct conversations the person is in that already have a message, newest activity first, with unread counts and the newest message preview. A channel is not part of this list, so use search to find one by name.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `cursor` | no | string (max 200) |  |
| `limit` | no | integer (min 1; max 50) |  |

### `get_thread`

**Get conversation messages**

Read one page of a conversation timeline as plain text. Use before, after or around a message id to page.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `conversationId` | yes | string (min 1; max 64) |  |
| `before` | no | string (max 64) |  |
| `after` | no | string (max 64) |  |
| `around` | no | string (max 64) |  |
| `limit` | no | integer (min 1; max 50) |  |

### `list_members`

**List workspace members**

List the workspace directory: user id, display name, role, position, seniority, availability, top skills and open milestone count. Emails, contact links and rates are never included. Filter by name, position or skill with search. Use suggest_assignees when you need a ranked owner for a milestone.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `search` | no | string (max 100) | Match a name, position, department or skill name. |
| `limit` | no | integer (min 1; max 100) | Rows to return. Defaults to the whole directory. |

### `list_notifications`

**List notifications**

Read the person's bell: what happened, where it links and whether it is unread.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `cursor` | no | string (max 200) |  |
| `limit` | no | integer (min 1; max 50) |  |

## writes (6 tools)

### `create_comment`

**Comment on a milestone**

Post a comment or a reply on a milestone. Markdown is supported. A person mention is written @[Name](user:<id>) and an environment key as $KEY. This is client visible. The person confirms it in the client, or approves it in Handoff if the client cannot prompt. Never claim it is posted unless the result says executed.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `markdown` | yes | string (min 1; max 64000) |  |
| `parentId` | no | string (max 64) | Reply to this root comment id. |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `update_comment`

**Edit a comment**

Edit one of your own milestone comments. Markdown is supported. The person confirms in the client, or approves in Handoff if the client cannot prompt. Delete is not available.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `commentId` | yes | string (min 1; max 64) |  |
| `markdown` | yes | string (min 1; max 64000) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `send_message`

**Send a message**

Send a direct or channel message. Markdown is supported. This is client visible. The person confirms it in the client, or approves it in Handoff if the client cannot prompt. Never claim it is sent unless the result says executed.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `conversationId` | yes | string (min 1; max 64) |  |
| `markdown` | yes | string (min 1; max 64000) |  |
| `parentId` | no | string (max 64) | Reply inside a thread, using the root message id. |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `create_document`

**Create a document**

Create a project document from markdown. Internal pages are staff only; shared pages are visible to clients. This is client visible when shared. The person confirms it in the client, or approves it in Handoff if the client cannot prompt.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `title` | yes | string (min 1; max 200) |  |
| `markdown` | yes | string (min 1; max 64000) |  |
| `kind` | no | string (max 32) | requirement, note, reference or another declared kind. |
| `visibility` | no | `internal` / `shared` | Defaults to internal. |
| `milestoneId` | no | string (max 64) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `update_document`

**Update a document**

Update a document's title, visibility or body. Pass expectedUpdatedAt from get_document so a newer human edit becomes stale instead of being overwritten. The person confirms it in the client, or approves it in Handoff if the client cannot prompt.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `documentId` | yes | string (min 1; max 64) |  |
| `title` | no | string (min 1; max 200) |  |
| `markdown` | no | string (min 1; max 64000) |  |
| `visibility` | no | `internal` / `shared` |  |
| `expectedUpdatedAt` | no | string (max 40) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `update_milestone`

**Update a milestone**

Update a milestone: title, description, status, dates, estimate, assignees, phase, version or branch. This is not a scope change and normally runs immediately. Pass expectedUpdatedAt from get_milestone to avoid overwriting a newer human edit.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `title` | no | string (min 1; max 200) |  |
| `description` | no | string (max 64000) |  |
| `status` | no | string (max 32) | One of todo, in_development, in_testing, ready, in_review, blocked, done or cancelled. |
| `statusNote` | no | string (max 500) | Required by the API when the status becomes blocked. |
| `startDate` | no | string / null |  |
| `dueDate` | no | string / null |  |
| `estimateMinutes` | no | integer / null |  |
| `assigneeUserIds` | no | array of string |  |
| `tagIds` | no | array of string | Replaces the whole tag set on this milestone. |
| `branchName` | no | string (min 1; max 200) |  |
| `phaseNumber` | no | integer / null |  |
| `version` | no | string / null |  |
| `expectedUpdatedAt` | no | string (max 40) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

## uploads (3 tools)

### `upload_attachment`

**Upload an attachment**

Upload one file from base64 and return a URL to embed. Images accept PNG or JPEG up to 5 MB, other files accept PDF, Office, text or ZIP up to 10 MB. Use the URL as ![alt](url) for an image or [name](file:url) for a file.

Annotations: readOnly=false, destructive=false, idempotent=false.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `filename` | yes | string (min 1; max 200) |  |
| `contentType` | yes | string (min 3; max 100) |  |
| `dataBase64` | yes | string (min 1) | The file bytes, base64 encoded. |
| `surface` | no | `comment` / `document` / `milestone` / `project` / `channel` | Where it will be used. A project logo or a channel avatar must be an image. Defaults to comment. |

### `complete_upload`

**Complete an upload**

Check one pending upload after upload_attachment returned status pending. Returns the URL once the verification worker has accepted the file.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `uploadId` | yes | string (min 1; max 64) |  |

### `get_attachment`

**Open an attachment**

Open an attachment from a /files/... URL returned by upload_attachment or found in content. Images come back as image content, text and code as text, and PDF or Office files as metadata plus a link the person can open. The attachment must belong to this workspace.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `url` | yes | string (min 1; max 2000) | A /files/... path or an absolute URL that contains one. |

## commitments (1 tools)

### `decide_change_request`

**Decide a change request**

Accept or decline an open change request. This is a formal decision. The person confirms it in the client, or approves it in Handoff if the client cannot prompt. Never claim it is recorded unless the result says executed.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `changeRequestId` | yes | string (min 1; max 64) |  |
| `decision` | yes | `accept` / `decline` |  |
| `note` | no | string (max 500) |  |
| `clientNonce` | yes | string (min 8; max 64) |  |

## change-requests (5 tools)

### `list_change_requests`

**List change requests**

List a milestone's change requests with status, requester, decision and a plain text body. Use get_change_request for one.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |

### `get_change_request`

**Get a change request**

Read one change request, including its plain text body, requester, decision and whether you can edit or withdraw it.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `changeRequestId` | yes | string (min 1; max 64) |  |

### `create_change_request`

**Raise a change request**

Raise a change request on a milestone from markdown. This is a formal ask on client work. The person confirms in the client, or approves in Handoff if the client cannot prompt.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `title` | yes | string (min 1; max 200) |  |
| `markdown` | yes | string (min 1; max 64000) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `update_change_request`

**Edit a change request**

Change the title or body of an open change request. The person confirms in the client, or approves in Handoff if the client cannot prompt.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `changeRequestId` | yes | string (min 1; max 64) |  |
| `title` | no | string (min 1; max 200) |  |
| `markdown` | no | string (min 1; max 64000) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `withdraw_change_request`

**Withdraw a change request**

Pull back an open change request. The history stays. The person confirms in the client, or approves in Handoff if the client cannot prompt.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `changeRequestId` | yes | string (min 1; max 64) |  |
| `note` | no | string (max 500) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

## environments (2 tools)

### `create_environment`

**Create an environment**

Create a project environment such as Development or Production. Project admins and owners only. The person confirms if the planning mode asks.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `name` | yes | string (min 1; max 80) |  |
| `description` | no | string (max 500) |  |
| `position` | no | integer (min 0; max 99) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `create_environment_variable`

**Add an environment variable name**

Add a variable key and note to an environment without a value. Use this to lay out what an environment needs. The value is never set by the agent; a person fills it in. The new row shows as Not set.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `environmentId` | yes | string (min 1; max 64) |  |
| `key` | yes | string (min 1; max 200) | The variable name, for example DATABASE_URL. |
| `note` | no | string (max 500) | What the value is for, and where to get it. |
| `restricted` | no | boolean | Restricted variables need an admin to reveal them. |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

## diagrams (12 tools)

### `get_diagram_catalog`

**Get the diagram catalog**

Call this before creating or editing a diagram. Returns supported diagram kinds, shape groups, valid tones, icon keys, field formats, edge styles/routing/markers/handles, layout directions, graph limits, node data semantics and the recommended workflow. It does not list every shape; call list_diagram_shapes for shape ids and default data.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| — | — | — | No input parameters. |

### `get_diagram_template`

**Get a diagram template**

Return the starter graph for one diagram kind as a concrete reference: shapes, node data, edges and labels that render well in Handoff. Use it to see canonical usage for ERD fields, class members, sequence participants, state symbols or wireframes. You do not have to copy it; any shape can be used in any kind.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `kind` | yes | `blank` / `flowchart` / `erd` / `use_case` / `class` / `state` / `sequence` / `architecture` / `mindmap` / `wireframe` | Diagram kind preset. Any shape can still be used in any kind. |

### `list_diagram_shapes`

**List diagram shapes**

List every renderer shape id with its label, group and default node data. Use the shape value in node data.shape. Shapes are not restricted by diagram kind. Filter by group (basic, flowchart, database, uml, architecture, wireframe, mindmap, containers) or search by name. Defaults are examples (label, tone, icon, sample fields); only the shape, tone, icon and label defaults are filled automatically when you omit them.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `group` | no | string (max 64) |  |
| `search` | no | string (max 100) |  |
| `offset` | no | integer (min 0; max 10000) |  |
| `limit` | no | integer (min 1; max 200) |  |

### `list_diagrams`

**List diagrams**

List a project's diagrams, newest activity first, with id, title, kind, visibility and archive state. Supports search, kind and visibility filters and paging. Use get_diagram to read the graph.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `search` | no | string (max 100) |  |
| `kind` | no | `blank` / `flowchart` / `erd` / `use_case` / `class` / `state` / `sequence` / `architecture` / `mindmap` / `wireframe` | Diagram kind preset. Any shape can still be used in any kind. |
| `visibility` | no | `internal` / `shared` | Internal is staff only; shared is visible to clients. Defaults to internal. |
| `archived` | no | boolean |  |
| `page` | no | integer (min 1; max 10000) |  |
| `pageSize` | no | integer (min 1; max 50) |  |

### `get_diagram`

**Get a diagram**

Read one diagram: metadata, viewer capabilities, graph meta, total counts and paged nodes and edges. Defaults to 20 nodes and 40 edges per call because tool results are capped; check page.nodeHasMore/page.edgeHasMore and pass nextNodeOffset/nextEdgeOffset to continue, or pass nodeIds/edgeIds to fetch specific elements. Use the returned updatedAt for expectedUpdatedAt on later writes.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `diagramId` | yes | string (min 1; max 64) |  |
| `nodeIds` | no | array of string | Fetch only these node ids. |
| `edgeIds` | no | array of string | Fetch only these edge ids. |
| `nodeOffset` | no | integer (min 0; max 10000) |  |
| `nodeLimit` | no | integer (min 1; max 200) |  |
| `edgeOffset` | no | integer (min 0; max 10000) |  |
| `edgeLimit` | no | integer (min 1; max 400) |  |

### `create_diagram`

**Create a diagram**

Create a diagram in a project. Creates an empty canvas by default; pass nodes and/or edges for a complete first version, or useTemplate true to seed the kind's starter template. Omit positions and sizes to get sensible defaults, and pass autoLayout true to arrange nodes with dagre. Call get_diagram_catalog and list_diagram_shapes first so every shape, tone, icon and edge enum is valid; call get_diagram_template to see a canonical example. This write follows the planning mode; only claim it exists when the result status is executed.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `title` | yes | string (min 1; max 200) |  |
| `kind` | no | `blank` / `flowchart` / `erd` / `use_case` / `class` / `state` / `sequence` / `architecture` / `mindmap` / `wireframe` | Diagram kind preset. Any shape can still be used in any kind. |
| `visibility` | no | `internal` / `shared` | Internal is staff only; shared is visible to clients. Defaults to internal. |
| `useTemplate` | no | boolean | Seed the kind starter template when no nodes, edges or meta are supplied. |
| `nodes` | no | array of object |  |
| `edges` | no | array of object |  |
| `meta` | no | object |  |
| `autoLayout` | no | boolean / object | Pass true to auto-arrange after this call with dagre, or an object with direction, nodeSpacing and rankSpacing. |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the identical action. |

### `update_diagram`

**Update diagram metadata**

Change a diagram's title, kind or visibility without touching its graph. Pass expectedUpdatedAt from get_diagram to refuse overwriting a newer edit. Use edit_diagram, set_diagram_graph or layout_diagram for graph changes.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `diagramId` | yes | string (min 1; max 64) |  |
| `title` | no | string (min 1; max 200) |  |
| `kind` | no | `blank` / `flowchart` / `erd` / `use_case` / `class` / `state` / `sequence` / `architecture` / `mindmap` / `wireframe` | Diagram kind preset. Any shape can still be used in any kind. |
| `visibility` | no | `internal` / `shared` | Internal is staff only; shared is visible to clients. Defaults to internal. |
| `expectedUpdatedAt` | no | string (max 40) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the identical action. |

### `set_diagram_graph`

**Replace the whole diagram graph**

Replace a diagram's entire graph with the given nodes and edges. Every existing node and edge not present in the new arrays is removed, so use edit_diagram for small changes. Omit x/y/width/height to use shape defaults; pass autoLayout true to arrange nodes. meta.kind changes the diagram kind when supplied. Pass expectedUpdatedAt from get_diagram.

Annotations: readOnly=false, destructive=true, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `diagramId` | yes | string (min 1; max 64) |  |
| `nodes` | yes | array of object |  |
| `edges` | yes | array of object |  |
| `meta` | no | object |  |
| `autoLayout` | no | boolean / object | Pass true to auto-arrange after this call with dagre, or an object with direction, nodeSpacing and rankSpacing. |
| `expectedUpdatedAt` | no | string (max 40) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the identical action. |

### `edit_diagram`

**Edit a diagram graph**

Apply a batch of graph operations atomically: addNodes, updateNodes, removeNodeIds, addEdges, updateEdges, removeEdgeIds and optional autoLayout. Removing a node automatically removes its edges. Node/edge data merges by default so only the keys you pass change; use dataMode replace to replace a data object and unsetDataKeys to delete keys. Edges can connect nodes added in the same call. Pass expectedUpdatedAt from get_diagram.

Annotations: readOnly=false, destructive=true, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `diagramId` | yes | string (min 1; max 64) |  |
| `addNodes` | no | array of object |  |
| `updateNodes` | no | array of object |  |
| `removeNodeIds` | no | array of string |  |
| `addEdges` | no | array of object |  |
| `updateEdges` | no | array of object |  |
| `removeEdgeIds` | no | array of string |  |
| `autoLayout` | no | boolean / object | Pass true to auto-arrange after this call with dagre, or an object with direction, nodeSpacing and rankSpacing. |
| `expectedUpdatedAt` | no | string (max 40) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the identical action. |

### `layout_diagram`

**Lay out a diagram**

Automatically arrange a diagram with dagre using edges as ranks. Choose direction LR (default), TB, RL or BT and optional spacing. Optionally pass nodeIds to lay out only a subset; other nodes keep their positions. Pass expectedUpdatedAt from get_diagram.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `diagramId` | yes | string (min 1; max 64) |  |
| `direction` | no | `LR` / `TB` / `RL` / `BT` |  |
| `nodeSpacing` | no | number (min 10; max 500) |  |
| `rankSpacing` | no | number (min 20; max 1000) |  |
| `nodeIds` | no | array of string |  |
| `expectedUpdatedAt` | no | string (max 40) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the identical action. |

### `archive_diagram`

**Archive a diagram**

Archive a diagram. It leaves the active library and becomes read only, but the graph and history stay. Restore with restore_diagram. Owner or admin only.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `diagramId` | yes | string (min 1; max 64) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the identical action. |

### `restore_diagram`

**Restore a diagram**

Restore an archived diagram so it returns to the active library and becomes editable again. Owner or admin only.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `diagramId` | yes | string (min 1; max 64) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the identical action. |

## time (10 tools)

### `get_running_timers`

**Get running timers**

List the timers currently running for the person this agent acts for, including the project, milestone and elapsed closed seconds.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| — | — | — | No input parameters. |

### `list_time_entries`

**List time entries**

List time entries for a date range, optionally narrowed to a project, milestone or person. Answers the visible entries only.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `from` | no | string (min 10; max 40) | An ISO 8601 instant, for example 2026-12-12T09:30:00.000Z. |
| `to` | no | string (min 10; max 40) | An ISO 8601 instant, for example 2026-12-12T09:30:00.000Z. |
| `projectId` | no | string (max 64) | Project id. Omit both ids for the workspace timer. |
| `milestoneId` | no | string (max 64) | Milestone id. Requires projectId. |
| `userId` | no | string (max 64) |  |

### `get_time_summary`

**Get a time summary**

Total tracked time for a range, grouped by day, project, milestone, person or milestone status. Returns exact seconds.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `from` | no | string (min 10; max 40) | An ISO 8601 instant, for example 2026-12-12T09:30:00.000Z. |
| `to` | no | string (min 10; max 40) | An ISO 8601 instant, for example 2026-12-12T09:30:00.000Z. |
| `projectId` | no | string (max 64) | Project id. Omit both ids for the workspace timer. |
| `milestoneId` | no | string (max 64) | Milestone id. Requires projectId. |
| `groupBy` | no | `day` / `project` / `milestone` / `user` / `status` |  |

### `get_milestone_time`

**Get milestone time**

Tracked time and estimate for one milestone, including the per person split when the caller may see team time, and whether the workspace shares time with clients.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |

### `get_project_time`

**Get project time**

The project Time tab: tracked against estimate, the per person split and the daily totals for a range. Clients see only what the workspace allows.

Annotations: readOnly=true, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `from` | no | string (min 10; max 40) | An ISO 8601 instant, for example 2026-12-12T09:30:00.000Z. |
| `to` | no | string (min 10; max 40) | An ISO 8601 instant, for example 2026-12-12T09:30:00.000Z. |

### `start_timer`

**Start a timer**

Start a timer on the workspace, a project or a milestone. Starting the same target twice returns the running timer instead of creating a duplicate. The response includes the heartbeat interval the agent should follow.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | no | string (max 64) | Project id. Omit both ids for the workspace timer. |
| `milestoneId` | no | string (max 64) | Milestone id. Requires projectId. |
| `note` | no | string (max 2000) |  |
| `billable` | no | boolean | Only the workspace timer can be billable. |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `stop_timer`

**Stop a timer**

Stop one timer session by its session id. Stopping a stopped session is safe and returns the final entry.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `sessionId` | yes | string (max 64) |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `log_time`

**Log completed time**

Log a completed entry with a start and end instant. The API splits it at milestone status changes so the attribution stays exact.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | no | string (max 64) | Project id. Omit both ids for the workspace timer. |
| `milestoneId` | no | string (max 64) | Milestone id. Requires projectId. |
| `startedAt` | yes | string (min 10; max 40) | An ISO 8601 instant, for example 2026-12-12T09:30:00.000Z. |
| `endedAt` | yes | string (min 10; max 40) | An ISO 8601 instant, for example 2026-12-12T09:30:00.000Z. |
| `note` | no | string (max 2000) |  |
| `billable` | no | boolean |  |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `update_time_entry`

**Correct a time entry**

Correct the note, billable flag or times of one entry. A timer split by a status change can only have its note and billable flag changed.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `entryId` | yes | string (max 64) |  |
| `note` | no | string (max 2000) |  |
| `billable` | no | boolean |  |
| `startedAt` | no | string (min 10; max 40) | An ISO 8601 instant, for example 2026-12-12T09:30:00.000Z. |
| `endedAt` | no | string (min 10; max 40) | An ISO 8601 instant, for example 2026-12-12T09:30:00.000Z. |
| `clientNonce` | yes | string (min 8; max 64) | A unique key for this action, 8 to 64 letters, numbers, underscores or hyphens. Reuse it when retrying the same action. |

### `heartbeat_timers`

**Heartbeat timers**

Refresh the heartbeat on the caller's active timers. Call this every 30 to 60 seconds while an agent timer runs, otherwise the sweeper stops it after five minutes.

Annotations: readOnly=false, destructive=false, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `entryIds` | yes | array of string |  |

## file-changes (1 tools)

### `record_milestone_file_changes`

**Record milestone file changes**

Record which files you changed while working on a milestone and why, for the staff-only Files changed tab. Call after the work is done, before your final reply. Group files under the shared reason that caused them. Each file records its path, change type (added, modified, deleted or renamed) and one plain-language sentence. Never include code, diffs, function names or line numbers. Use append for a new report, replace to rewrite the whole record, or replace with an empty groups array to clear it. Maximum 50 groups, 200 files per group and 500 files total. Runs immediately unless the connection asks for approval.

Annotations: readOnly=false, destructive=true, idempotent=true.

| Param | Required | Type / rules | Notes |
|---|---|---|---|
| `projectId` | yes | string (min 1; max 64) |  |
| `milestoneId` | yes | string (min 1; max 64) |  |
| `mode` | no | `append` / `replace` (default `append`) | append keeps earlier reports and adds groups; replace swaps the whole record and accepts empty groups to clear it. |
| `groups` | yes | array of object |  |
| `clientNonce` | yes | string (min 8; max 64) | Unique key for this report; reuse it when retrying the same report. |
