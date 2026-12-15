# Task Assignment — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Evidence hierarchy

1. Explicit user instruction naming a valid member and willingness.
2. `suggest_assignees` ranking and returned reasons for needed skills/text.
3. Visible profile fields from `list_members`: position, seniority, top skills, availability, open milestone count.
4. Project role/membership from `get_project`.
5. Absence of evidence → do not assign; ask.

## What the data cannot tell you

- True current capacity, absence, timezone, interest or quality.
- Hidden/unshared skills the caller cannot see.
- Contact details, rates or compensation (deliberately absent).
- Whether an assignee accepted the work.

## Updating assignments

Read current `assigneeUserIds`. Compose the complete final array. Example: existing `["usr_a"]`, add `usr_b` → send `["usr_a","usr_b"]`. To remove `usr_a` → `["usr_b"]`. Use `expectedUpdatedAt`; on stale, reconcile with the latest set before updating. Report an assignment as done only on `executed`.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
