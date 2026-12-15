---
name: file-change-recording
description: >-
  Records which files changed during a milestone and why using the Ultra Handoff `record_milestone_file_changes` tool for the staff-only Files changed tab. Use after coding or file-editing work, before the final reply, when asked to update/clear the files-changed record, or when grouping file changes by plain-language reason.
---

# File Change Recording

`record_milestone_file_changes` writes the milestone’s staff-only Files changed tab. It stores reason groups with file paths, change types and plain-language summaries. It is a reporting tool: it does not edit files and its write data is not the change itself.

## When to use

- You (the agent) have finished changing repository files for a milestone and need to fill the staff-only Files changed record.
- A person asks to record, rewrite, append or clear the Files changed tab for a milestone.
- You need to explain what changed in files for a non-engineer reader without code detail.

**Do not use for:** Changing the files themselves (this tool only records metadata), writing the milestone handover comment, or anything where you did not actually change files.

## Scope and non-negotiable rules

- Call it after the file work is done and before your final reply. Report only files you actually added, modified, deleted or renamed; never invent a file list.
- Write for a non-engineer: group files under the shared reason that caused them. Reason is plain language up to 500 characters; each file summary is one short sentence up to 300 characters.
- Never include code, diffs, function names, line numbers or technical implementation detail in reasons or summaries.
- Paths are repository-relative with forward slashes, no leading slash and no `..` parent segments. Use the real path from the work.
- Max 50 groups, 200 files per group and 500 files total. If the change set exceeds a limit, group more broadly or report which files were omitted; never invent paths or split one milestone record across made-up milestones.
- Default mode is `append`, which keeps earlier reports. `replace` rewrites the entire record; `replace` with `groups: []` clears it. Use replace/clear only on explicit request.
- Use a unique clientNonce and reuse it only to retry the identical report. A result is complete only when it reports executed; pending approval and throttling are not success.

## Inputs to establish

1. Verified `projectId` and `milestoneId` from the project/milestone you worked in.
2. The actual list of changed repository-relative file paths and each change type: added, modified, deleted or renamed.
3. Why those files changed, clustered into shared reasons, and one plain sentence per file.
4. Whether this is a new report (append), a full rewrite (replace), or an explicit clear.

## Workflow

1. Confirm the milestone id and that the file work is complete. If a milestone is unknown, resolve it with `list_milestones`/`get_milestone`; never invent ids.
2. List the files actually changed from your work or verified git/filesystem output in the external coding environment. Deduplicate paths.
3. Cluster files by the reason that caused them. A reason like "Add notification preferences" can contain API, UI, tests and docs. Separate unrelated reasons into separate groups.
4. Write each file summary as one plain sentence about user-visible or logical change; remove function names, line numbers, code, and diff jargon.
5. Check paths and counts against the schema limits.
6. Call `record_milestone_file_changes` with projectId, milestoneId, mode (default append), groups and a fresh clientNonce.
7. If the result reports executed, report what was recorded. If it reports approval_required or pending, tell the person it awaits approval. If throttled, wait retryAfterMs and retry the identical call with the same nonce.
8. There is no MCP tool to read the Files changed tab back, so do not claim you verified the stored record; verification is limited to the executed result and your validated input. If a read is needed, ask a person to inspect the tab in Handoff.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `record_milestone_file_changes` | projectId, milestoneId, groups[], mode?, clientNonce. Staff-only Files changed record. |
| `list_milestones` / `get_milestone` | Resolve/confirm the milestone and context before recording; not for reading the file record. |
| `create_comment` | Optional separate handover comment; do not duplicate the file list there. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Group by shared cause, not by file extension or folder. A single cause may span code, tests, docs and config.
- Use a verb-led reason a non-engineer understands: "Let customers choose email or SMS alerts", not "Refactor NotificationService and add DTOs".
- Summary examples: "Adds the setting that lets a customer turn email updates on or off." rather than "Adds updatePreferences() to UserController".
- Append a new group for additional work later in the same milestone rather than replacing earlier reports, unless the user asks to rewrite the record.
- Do not record environment values, secrets, customer data or internal hostnames. Paths and summaries are still staff-visible records.
- If no files changed, do not fabricate a group: `groups` still requires at least one group for append; omit the call and explain no file changes were made. Clearing requires replace with an empty groups array and explicit confirmation.

## Validation

1. The call used verified project and milestone ids and real relative paths.
2. Every file belongs to exactly one reason group; counts are within 50 groups/500 files/200 per group.
3. Summaries are one sentence, no code/function names/line numbers, and understandable to a non-engineer.
4. Append vs replace/clear matches the user’s intent. Clearing was explicitly confirmed.
5. Result handling is honest; no claim of reading back a record when no read tool exists.

## Failure handling

- approval_required/pending — the Files changed record is not saved yet; tell the person and wait. Do not resubmit with a new nonce.
- throttled — wait retryAfterMs and retry the identical report with the same nonce.
- validation error (bad path, enum, limit) — fix the offending group/file and resend with a new nonce; do not drop required fields.
- unknown project/milestone — ask or resolve with read tools; do not guess an id.
- no file changes — do not call the tool; say no files were changed.

## Common mistakes

| Bad | Good |
|---|---|
| Listing every function/line number | Write one plain sentence per file about what changed. |
| Grouping by folder ("src/api", "src/ui") | Group by the shared reason that caused the changes. |
| Calling replace for a second batch | Append new groups; replace rewrites the whole record and needs intent. |
| Saying the record was verified in the UI | State only that the tool result was executed; no read-back tool exists. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
