# Milestone Management — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Milestone description shape

```markdown
## Outcome
One paragraph.

## Scope
- In scope ...
- Out of scope ...

## Acceptance criteria
- [ ] Observable criterion 1
- [ ] Observable criterion 2

## Dependencies
Requires milestone `M-12` because ...

## Verification notes
Commands/evidence expected.

## Risks / assumptions
```

## Checklist and status rules

- `toggle_checklist` takes `itemId` from `get_milestone` checklist array and `checked` boolean. Checklist lines are authored with `- [ ]`.
- `blocked` and `cancelled` need a reason in `statusNote`; a blocked status should name who can unblock and any fallback.
- Mark done only when acceptance evidence exists and authority permits; otherwise ready/in_review.
- Scope entries (`create_scope_entry`, `update_scope_entry`, `get_scope_entry`) offer named client-visible sections; no delete.
- A project has no task/dependency graph. Put dependencies in prose.

## Concurrency and roles

Read before update; use `expectedUpdatedAt`. Locking/unlocking needs owner/admin. Tag ids come from `list_milestone_facets`; tags replace as a whole set.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.


## File-change report

After code/file work is done, call `record_milestone_file_changes(projectId,milestoneId,groups,mode?,clientNonce)`. Each group has a plain-language `reason` and `files[]` with repository-relative `path` (forward slashes, no leading slash or `..`), `changeType` (`added`/`modified`/`deleted`/`renamed`) and one short no-jargon `summary` (no code, diffs, function names or line numbers). Default mode `append` keeps prior reports; `replace` rewrites and `replace` + `groups:[]` clears. Staff-only, no MCP read-back. Limits: 50 groups, 200 files/group, 500 files total.
