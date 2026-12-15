# Example: release 1.4 go/no-go for Orbit

**User:** "Is version 1.4 ready to ship Friday? Prepare the go/no-go record."

1. `list_milestone_facets` → 1.4 exists. `list_milestones` `{"projectId":"prj_orbit","versions":["1.4"],"status":"all","pageSize":50}` returns 7 milestones: 4 done, 1 in_testing, 1 ready, 1 blocked (SMS provider).
2. `get_milestone` and linked docs show CSV import has one unchecked criterion lacking evidence; SMS blocked has statusNote provider account not connected. If SMS is in 1.4 scope, scope decision is needed. `list_change_requests` for the milestone confirms no accepted scope removal.
3. `get_project` shows staging/production URLs only; no deployment tool exists. Readiness: **No-go currently** — missing CSV verification evidence, unresolved SMS scope, no migration/rollback evidence if DB changes exist.
4. Create internal "Release 1.4 go/no-go" doc with the checklist, blockers and required decisions/owners. Prepare separate client-safe release notes only once content is confirmed, marking breaking changes. Do not mark milestones done or say shipped.
5. If the user later supplies observed deployment evidence, append a dated "Released" section with source/who/when and post-release checks; keep the earlier no-go record history.
