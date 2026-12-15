# Task Management — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Mapping requested task fields to supported records

| Requested | Where it goes |
|---|---|
| Objective | Milestone outcome / scope entry heading |
| Scope | Scope entry markdown or milestone Scope section |
| Technical details | Milestone description note, scope entry, or linked technical doc |
| Acceptance criteria | `- [ ]` lines in milestone description checklist |
| Priority | No priority field in MCP schema; state priority in milestone description/comment or use documented tag convention (not enforced) |
| Status | Milestone status only, not per step |
| Assignee | Milestone assigneeUserIds only |
| Dependencies | Explicit text in milestone/scope; no graph enforcement |
| Testing requirements | Scope entry/checklist line plus linked test plan |

`create_scope_entry(projectId,milestoneId,title,markdown,clientNonce)` makes a named client-visible scope section. `update_scope_entry` changes title/markdown; no delete. Use scope entry ids from `get_milestone`.

## When to split a milestone

Split when a step has a different owner, can ship independently, needs separate acceptance or is large enough to hide progress. Do not split purely by technical layer if the outcome is only verifiable together.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
