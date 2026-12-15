# File Change Recording — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Purpose and surface

`record_milestone_file_changes` records metadata for the milestone’s **staff-only Files changed tab**. It is part of a coding-work handoff, not a code-editing operation. Clients do not see this staff-only record; still avoid secrets and sensitive internal detail.

Call it **after the work is done, before your final reply**. If work spans several milestones, record only files belonging to each milestone and use that milestone’s id. Never record files that were not actually changed.

## Exact input

- `projectId` (required, 1–64 chars)
- `milestoneId` (required, 1–64 chars)
- `mode`: `"append"` (default) or `"replace"`
- `groups` (required array): 1–50 groups for append/non-empty replace; 1–200 files per group; max 500 files total.
  - `reason` (1–500 chars): why these files changed, plain language.
  - `files[]`: `path` (1–500, repo-relative with forward slashes, no leading slash, no `..`), `changeType` (`added`, `modified`, `deleted`, `renamed`), `summary` (1–300 chars, one simple sentence, no function names/line numbers/code).
- `clientNonce` (8–64 chars, `[A-Za-z0-9_-]+`)

## Append, replace, clear

- **Append (default):** add a new report of reason groups; earlier reports remain. Use for the normal end-of-work report and for later batches in the same milestone.
- **Replace with groups:** swap the entire record for the supplied groups. Use only when asked to rewrite/correct the whole record.
- **Replace with `groups: []`:** clears the record. This is destructive; require explicit confirmation and say what will be cleared.
- No read tool exists for the Files changed tab. Treat the executed result as confirmation of the write, not proof of the stored display; a person can verify in the app.

## Grouping examples

**Good reason:** "Let customers control which notifications they receive"
- `apps/web/src/routes/settings/notifications.tsx` — added — "Adds a settings page where customers choose email, SMS or in-app updates."
- `apps/api/src/routes/preferences.ts` — modified — "Saves each customer’s notification choices and rejects unsupported channels."
- `apps/api/src/routes/preferences.test.ts` — added — "Checks the saved choices and invalid-channel responses."

**Bad:** three groups called "API changes", "frontend changes", "tests" with summaries like "Updated updatePreferences() and added DTO". Grouping by folder hides why the change matters.

## Choosing files under the limit

Include the substantive files changed, grouped by reason. If the changes exceed 500 files or 50 reasons, report that the full set does not fit, group more broadly, and tell the user how many files were omitted. Never fabricate or truncate paths into invalid forms.

## Privacy and wording

- No secrets, real environment values, customer data or internal hostnames in reasons/paths/summaries.
- Avoid jargon: "allows a customer to reset their password" beats "introduces PasswordResetTokenService". Still name the logical feature.
- For deleted/renamed files, use the true change type and plain reason; this tool records file changes, not resource deletion in Handoff.

## Relationship to other records

The file-change report complements, but does not replace, the milestone handover comment, test report or code review. Do not paste the whole file list into a client-visible comment; summarize outcomes there. No Handoff tool reads this record through MCP at this time.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
