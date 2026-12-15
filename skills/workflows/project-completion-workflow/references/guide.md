# Project Completion Workflow — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Completion gates

1. **Definition:** confirm criteria/scope and audience.
2. **Evidence audit:** each milestone/requirement → status, evidence link, gaps.
3. **Residual work:** uncompleted/blocked items, owners, acceptance/deferral decisions (by authorized person), follow-up paths.
4. **Handover package:** overview, docs map, architecture, setup/ops, env keys/owners, verification summary, known limitations, external system locations, support roles.
5. **Review:** documentation-review for shared docs; check secrets, accuracy and completeness.
6. **Communication:** final status to internal/client audiences separately; say what is verified, what remains, where records are.
7. **Closure:** update statuses only with evidence/authority; create follow-up milestones for accepted remaining work.
8. **Archive (optional, explicit):** only on clear confirmation; archive_project makes project read-only and can be reversed with unarchive_project.

## Not possible via MCP

Deleting the project, exporting/zipping records, transferring ownership, changing member access, collecting final payment, signing acceptance, revoking environment values. Explain boundaries; a person handles them in the app/external systems.

## Handover doc index

| Doc | Audience | Purpose | Link/ID |
|---|---|---|---|
| Project overview | shared | outcome and system map | |
| Architecture | internal/shared | how it works | |
| Setup/runbooks | internal | operate/support | |
| Env configuration | internal | key names/owners, no values | |
| Verification summary | shared/internal | evidence and gaps | |
| Known limitations/follow-ups | appropriate | honest residual risk | |

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
