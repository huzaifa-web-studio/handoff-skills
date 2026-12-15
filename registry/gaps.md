# Missing MCP capabilities and workaround boundaries

Verified against `ultra-handoff` commit `1c2a4cf` on 2026-12-15. "Missing" means no registered tool in `apps/mcp/src/tools/` provides it at this commit. A configured workspace policy can further restrict what is listed here.

A skill must explain the limit, not simulate the missing action with an unrelated write.

| Workflow need | What exists | What is missing | Honest agent behaviour |
|---|---|---|---|
| Sprint management | `phaseNumber` and `version` fields on milestones; filters and facets | A Sprint entity, sprint dates, sprint goals, backlog carry-over, capacity and velocity | Use phases as ordered delivery stages and versions as release labels. Do not call them sprint objects or invent velocity. Track capacity as a documented assumption in a milestone/document, labelled as manual. |
| Phase lifecycle | Phase number on milestone create/update and facet list | Create/rename/reorder a phase, phase goal/status, start/end dates | Treat phases as numeric grouping labels. If a phase needs a goal or exit criteria, write it in a project document and reference its number. |
| Version lifecycle | Version label on milestones and facet list | Create/release a version object, release date/status | Use version labels consistently. Record release notes and status in a document or milestone. Never claim a release was shipped based only on the label. |
| Task management | Milestones, scope entries, checklist items, tags | Separate task/subtask entity with its own assignee, status and dependency link | Plan work at milestone level. Put finite steps in scope sections or checklist items. Dependencies are expressed in text or ordering; no dependency graph is stored by MCP. |
| Environment values and editing | Create environment and variable key row; list metadata | Reveal, set, update, rotate, delete variable; update/delete environment | Never ask the user to paste a secret into chat. Tell them to set the named variable in Handoff. Do not claim a value exists just because a key does. |
| Deleting data | Archive/restore for projects and diagrams; unlink documents; withdraw change requests; graph node/edge removal inside a diagram | Delete for projects, milestones, documents, comments, messages, channels, tags, environments, variables, time entries | Use archive/withdraw/unlink where available. Otherwise say deletion is unavailable and offer a reversible correction. |
| Repository work | `repositoryUrl` on project only | Read/write code, branches, commits, pull requests, CI checks, test execution | Treat coding and verification as external work. Record links, commands, results and evidence in documents/comments. Never claim tests passed unless actually run in a code environment. |
| Deployment | Development/staging/production URLs on project | Deploy, rollback, inspect environments or logs | Write deployment plans/runbooks and record observed outcomes. State that MCP does not execute deployment. |
| Member administration | Directory and assignee suggestions | Invite, remove, change roles, set skills/availability, manage project membership | Use existing members only. Ask a workspace owner/admin to make membership changes in the app. Treat availability data as potentially stale. |
| Channel management | Create channel | Delete channel, add/remove participants, change visibility or name | Choose membership at creation. Direct people to the app for later changes. |
| Direct conversation creation | Send into an existing `conversationId`; list direct conversations with messages | Start a new direct conversation | Find an existing conversation via `list_conversations`. If none exists, use a comment/channel or tell the user to start the direct message in the app. Do not invent a conversation id. |
| Notifications | Read bell entries | Mark read, subscribe, change notification preferences | Report notifications; direct preference changes to the app. |
| Diagram export | Graph read and authoring | PNG/SVG/PDF export, import from external files | Describe/share the diagram inside Handoff. Do not promise a downloadable file. |
| Document lifecycle | Create, update, link/unlink | Delete, folders/page tree management, move across projects | Use titles/kinds and links. Archive is not offered for documents. |
| Project↔milestone dependencies | Text in milestone description/scope | Structured dependency relationships, critical-path or blocker graph | Record dependencies clearly in the description and verify ordering through reads. Do not imply the board enforces them. |
| Bulk operations | Individual tool calls | Atomic multi-entity transactions across tools | Verify each result. If a batch partially fails, report exactly what exists and resume from the failed item with fresh reads. |
| Approval history | Proposal/approval state returned per write | List or inspect all pending approvals from MCP | Inspect the tool result and ask the person to approve in the client or Handoff approval inbox. |
| Release/status analytics | Milestone board/facets, time summaries | Velocity, burndown, cumulative flow | Compute only transparent counts from fresh reads and state the formula and time window. Do not present estimates as forecasts with false precision. |

## Tool gaps that are deliberate security boundaries

- No secret value access, even for owners.
- No member removal or credential management by an agent.
- No compensation, rate, contact or email fields in member results.
- No irreversible delete tools.

Do not look for an alternate route to these operations. Documenting the boundary is the correct action.

## Milestone Files changed tab

`record_milestone_file_changes` can write the staff-only milestone Files changed record, but no MCP tool reads that record back. An agent can confirm an `executed` write result, not inspect how the UI displays the saved groups. A person can check the tab in Handoff. Clearing is possible only through `mode:"replace"` with an empty `groups` array and is destructive, so it requires explicit confirmation. The record is metadata about file work; it does not edit files or make changed files deployable.
