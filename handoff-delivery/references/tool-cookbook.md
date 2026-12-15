# Tool cookbook

Choose the smallest read that answers the question, then the smallest write that records the decision. Tool calls are context and money, and a long answer is not a better answer.

This file is the argument reference. If a signature here disagrees with the live schema, the live schema wins, and the difference should be fixed here in the same session.

## Session start

Call `get_agent_context` once at the start of a session. It returns:

- the person and their workspace role,
- the granted scopes and the approval mode per tool group,
- the daily budget and today's usage,
- the identity catalog: `catalog.avatarKinds` and `catalog.avatarIcons`,
- any running timers.

If `usage.writeBlocked` is true, only reads run. Say so instead of trying a write. If a `throttled` result comes back, follow its `retryAfterMs` and `hint` instead of retrying blindly.

## The gate as tool calls

| Gate | Calls, in order |
| --- | --- |
| G0 | `get_agent_context` |
| G1 | `get_milestone_board` |
| G2 | `get_milestone` |
| G3 | no write. Run the readiness checks against the record |
| G4 | `update_milestone` `{ status: "in_development", expectedUpdatedAt }` |
| G5 | `start_timer` (after the branch is checked out) |
| G6 | no Handoff writes while building, except a comment if something changes |
| G7 | `update_milestone` `{ status: "in_testing", expectedUpdatedAt }` |
| G8 | `create_document` `{ kind: "test", milestoneId }` |
| G9 | `toggle_checklist` `{ itemId, checked: true }` per item |
| G10 | `update_milestone` `{ status: "ready", expectedUpdatedAt }` |
| G11 | `create_comment`, `stop_timer` |

## Reads

| You need | Tool | Notes |
| --- | --- | --- |
| The workspace picture | `list_projects` | `search`, `limit` ≤50 (default 20). Returns id, slug, role, `hasMore` |
| One project, its people and your capabilities | `get_project` | `projectId` |
| Work by status | `get_milestone_board` | All columns with exact totals. `columnLimit` 10 to 100, default 50, and each column says whether it is capped |
| A filtered list | `list_milestones` | status, search, assignee ids, due, locked, phases, versions, tags, sort, page, pageSize |
| The values that exist | `list_milestone_facets` | phase numbers, version labels, tag catalog with ids |
| One milestone and its criteria | `get_milestone` | description text, checklist ids, branch, lock, linked docs, `updatedAt`, phase summary |
| A scope section | `get_scope_entry` | Legacy. Read only if a milestone already has one |
| Time for a milestone or project | `get_milestone_time`, `get_project_time` | Tracked against estimate |
| Total tracked time by day, project, milestone, person or status | `get_time_summary` | `groupBy`: `day`, `project`, `milestone`, `user`, `status` |
| Individual time entries | `list_time_entries` | `from`, `to`, optional `projectId`, `milestoneId`, `userId` |
| Timers still running | `get_running_timers` | No arguments. Use it at session start and session end |
| Documents in a project | `list_documents` | Never returns bodies. `page`, `pageSize` ≤50 |
| One document | `get_document` | Plain text body, kind, visibility, linked milestones, `updatedAt` |
| A discussion | `list_comments` | Cursor paged roots, with replies inline. `limit` ≤50 |
| Change requests on a milestone | `list_change_requests` | Per milestone. Then `get_change_request` for one |
| One conversation timeline | `get_thread` | `before`, `after` or `around` a message id. `limit` ≤50 |
| Direct conversations and channels | `list_conversations` | Newest activity first, unread counts. No project filter |
| People | `list_members` | Search by name, position, department or skill. Returns role, seniority, availability, top skills, open milestone count. No email or rate |
| Assignee candidates | `suggest_assignees` | `skills` array or `text`, `limit` ≤10. Returns scores with reasons |
| Something by name | `search` | `q` 2 to 100 characters, `types`: people, projects, milestones, documents, comments, messages, channels |
| The bell | `list_notifications` | |
| Environment names | `list_environments` | Names, ids, variable counts. Never a value |
| Environment keys | `list_environment_keys` | Key, note, `restricted`, whether a value is set |
| An attachment | `get_attachment` | A `/files/...` URL. Images as image content, text as text, PDF or Office as text |

Do not page through a whole project to answer one question. `search` finds one record more cheaply than listing everything.

## Writes

| You want to | Tool | Group and default mode |
| --- | --- | --- |
| Create or edit a project | `create_project`, `update_project` | project, approval |
| Archive or restore | `archive_project`, `unarchive_project` | project, approval |
| Create a milestone | `create_milestone` | planning, auto |
| Change status, dates, assignees, branch, version | `update_milestone` | operational, auto |
| Change a milestone title or description | `update_milestone` | content, approval |
| Tick progress | `toggle_checklist` | operational, auto |
| Freeze or unfreeze the agreed scope | `lock_milestone`, `unlock_milestone` | commitment, approval. Owner or admin only |
| Create a project tag | `create_tag` | planning, auto |
| Write a comment or reply | `create_comment`, `update_comment` | content, approval. Edit your own only |
| Create or edit a document | `create_document`, `update_document` | content, approval |
| Record which files changed | `record_milestone_file_changes` | staff-only Files changed tab; group by shared plain-language reason; no code/function names/line numbers; append normally; replace rewrites, empty groups clears |
| Attach a document to a milestone | `link_document`, `unlink_document` | planning, auto. Unlink never deletes the document |
| Raise, edit or pull a change request | `create_change_request`, `update_change_request`, `withdraw_change_request` | commitment, approval |
| Decide a change request | `decide_change_request` | commitment, needs approval |
| Create a channel | `create_channel` | planning, auto. Workspace level, no `projectId` |
| Send a message | `send_message` | content, approval. Needs a `conversationId` |
| Upload a file | `upload_attachment`, `complete_upload` | attachment, auto |
| Create an environment or a key name | `create_environment`, `create_environment_variable` | planning, auto. No value, ever |
| Track time | `start_timer`, `stop_timer`, `heartbeat_timers`, `log_time`, `update_time_entry` | time, auto |
| Legacy scope sections | `create_scope_entry`, `update_scope_entry` | content, approval. Do not use for new scope |

There is no delete tool. Nothing in this skill can remove a record, and no scope unlocks one.

## Result rules

Every write returns a status. Treat it literally:

- `executed`: it happened. You may describe it as done.
- `approval_required` or `pending`: it is queued. A person approves in chat or in the web inbox. Do not claim it exists, and do not edit files that depend on it.
- `stale`: the target changed since you read it. Re-read and decide again.
- `throttled`: read the fields and wait. Do not spam.
- A tool error with a hint: follow the hint.

If the person approves in chat, the client retries the same call with the same `clientNonce`. The proposal is idempotent, so a retry cannot create two comments or two milestones.

Only `executed` counts as done, and that includes status changes. A milestone is not `in_development` because you asked.

## Argument rules

- **`clientNonce`**: 8 to 64 characters from `A-Z a-z 0-9 _ -`. One per intended action. Reuse it only to retry that same action, never for a different one.
- **`expectedUpdatedAt`**: pass the `updatedAt` from a fresh read when changing a milestone or a document. If a person edited it meanwhile, you get `stale` instead of overwriting them. Refresh it after every successful write from the result; if the result has none, re-read once.
- **Replace sets, not single items**: `tagIds` and `assigneeUserIds` replace the whole set. Read first, then send the full list.
- **`description` replaces the whole requirement body**, including the checklist. Read the current text before editing, and never send a partial document.
- **`statusNote`** is required when the status becomes `blocked`, and capped at 500 characters.
- **Ids, not slugs**, for projects, milestones, documents and conversations.
- **`toggle_checklist` requires `checked`.** A missing `checked` is a schema error, not a default.
- **`create_milestone` has no `branchName`.** It accepts `status`, `phaseNumber`, `version`, `assigneeUserIds`, `tagIds`, `estimateMinutes`, `startDate`, `dueDate`. To set a branch, `update_milestone`.
- **`start_timer` returns the timer session.** Keep its `sessionId` for `stop_timer`, and its entry id for `heartbeat_timers`.
- **`stop_timer` needs the `sessionId`**, not the project or milestone.
- **`upload_attachment` has no `clientNonce`.** It takes `filename`, `contentType`, `dataBase64`, `surface`.
- **`create_environment_variable` has no value parameter.** Key, note, `restricted`.
- **`create_environment` and the lock tools are owner or admin only.** You may be refused; ask, do not work around.

## Approval modes

The workspace sets a mode per group, and the person can change it per connection.

- Reads never need approval.
- Planning, operational, attachment and time are usually automatic, which lets an agent lay out a plan without a prompt per step.
- Content, project and commitment usually ask, because they are client visible or formal.
- A `blocked` group has no tools at all. If a tool is missing, it is blocked, not broken.

Never describe a change to a client visible surface as live until the result says `executed`.

## Time

- `start_timer` on the milestone while working. Keep the returned session.
- `heartbeat_timers` with the entry ids every 30 to 60 seconds. The sweeper stops a silent timer after five minutes, which under-reports the work.
- `stop_timer` with the `sessionId` at handover. A timer left running overnight destroys the estimate view.
- `log_time` for finished work, with ISO 8601 `startedAt` and `endedAt`. The API splits an entry at status changes so attribution stays exact.
- `update_time_entry` corrects a note or a time. A split entry can only have its note changed.
- `get_time_summary` with `groupBy` answers "how long did the phase take", not by adding up entries by hand.
- Leave `billable` alone unless the person asks. It is a commercial attribute, not a delivery one, and only the workspace timer can be billable.

## Uploads

`upload_attachment` takes base64, filename, content type and a surface: `comment`, `document`, `milestone`, `project` or `channel`.

- It returns a URL when verification finishes immediately, or `pending` with an `uploadId`.
- If it returns pending, call `complete_upload` with the `uploadId` until it returns the URL. Do not assume the file is there.
- Limits: images PNG or JPEG up to 5 MB; other files PDF, Office, text or ZIP up to 10 MB. Those are ceilings, not targets.
- `project` and `channel` accept images only, because they are logos and avatars.
- Read one back with `get_attachment` using the `/files/...` URL.

## Environments

`create_environment` and `create_environment_variable` create structure, never a value. A person fills values in the app.

- There is no tool that reveals, copies, exports or sets a value.
- The note is the useful part. It says what the key is, where to get it, its shape, and whether it differs per environment.
- Set `restricted: true` for anything that grants access; leave public configuration unrestricted.
- Full method, including the request comment: `references/environments.md`.

## Communication

- `create_comment` needs `projectId` and `milestoneId`. Use `parentId` to reply in a thread.
- Mentions are `@[Display Name](user:<id>)` from `list_members`. Environment keys are `$KEY`, and only resolve if the reader can read that environment.
- `update_comment` edits your own comment. Delete is not available.
- `send_message` needs a `conversationId` from `list_conversations`. Channels are workspace level, created with `create_channel`, and a project does not own one.
- One comment per decision, per handover, per blocker. See `references/records.md` for the shapes.

## Search and paging

- `search` is the cheapest way to find one record across people, projects, milestones, documents, comments, messages and channels. It needs at least two characters.
- `list_milestones` defaults to `active`. An empty answer usually means you forgot `status: "all"`, not that nothing exists.
- `get_milestone_board` caps cards per column and tells you when it did. If the count is higher than the cards, filter or page.
- `list_comments` is cursor paged. Page forward with `cursor`, do not re-fetch the first page.
- `list_documents` pages by number. Stop when the page is short.

## Thin request playbook

When the person says very little, do not stall and do not over-plan.

| They say | Do this |
| --- | --- |
| "Plan a site for my business" | `get_agent_context`, `list_projects` search, ask three questions from `references/planning.md`, then a project plus 4 to 6 milestones |
| "Add X to the project" | `search` for the project, `list_milestone_facets`, check the board, then decide milestone or change request |
| "Start working" | Declare the run contract, `get_milestone_board`, pick one, `get_milestone`, run the gate |
| "Build the whole thing" | Declare `continuous`, but run every gate per milestone and stop at the first failed readiness check |
| "Is it done?" | `get_milestone_board`, `get_milestone`, read the checklist and the `test` documents |
| "What did you do?" | `list_comments` and `list_documents` for the milestone, answer from the records, not from memory |
| "The client wants more" | `create_change_request` with the delta and impact, then wait |
| "Test it" | `in_testing`, verify, `test` document, tick, `ready` |
| "Deploy it" | Read `references/deployment.md`, check the readiness list, then the runbook, then the deployment report |
| "We need the key" | Declare the key on the environment, one comment, `blocked` if it stops the work |
| "It is stuck" | Name the category, `blocked` plus `statusNote`, one comment with options and a default |
| "Where are we?" | `get_milestone_board`, `get_running_timers`, `list_milestones` `status: "ready"`, then a five line answer |

The pattern is always the same: read the smallest thing that answers the question, act once, record the result where the person will look for it.

## Gotchas that have actually bitten

- Editing files before the `in_development` write returned `executed`.
- Running tests, then moving to `in_testing` to match the report.
- `expectedUpdatedAt` taken from the start of the session, so the first status write stales the second.
- Toggling a checklist item without `checked`, then treating the schema error as a tool failure.
- Sending `tagIds` with one new value and wiping the rest.
- Rewriting a milestone description and dropping the acceptance checklist.
- Creating a branch name from the title instead of using `branchName`.
- Starting a timer, then never stopping it, then reporting the estimate as if it were the work.
- Treating `pending` as a failure and creating a second proposal.
- `list_milestones` with no filters, seeing nothing, and concluding the project is empty.
- Calling `get_milestone_time` on a project that hides time, then reporting zero.
- Describing a queued approval as delivered.
- Creating a scope entry because the tool exists. It is legacy, and new clients read documents.
- Asking for a key value in chat instead of declaring the key and asking for it to be set in the app.

## Budget

- Batch independent reads in one turn.
- Prefer the board over listing every milestone, and `search` over listing every document.
- Do not re-read a milestone before every write. One read, carry the ids forward, refresh `updatedAt` from write results.
- Stop reading when the question is answered. A thorough answer that costs the day's budget is not thorough, it is expensive.
