# Example: plan a notification preferences feature

**User:** "Plan notification preferences for Project Orbit; don't create anything yet."

1. `list_projects` search Orbit → `prj_orbit`; `get_project`; `get_milestone_board` and `list_milestones` (status all) show no existing preferences work. `list_milestone_facets` shows phases [1,2], versions ["1.3","1.4"], existing tags.
2. `list_documents` search "notification" finds an existing spec that defines email digests only; gap is preference storage/UI.
3. Proposed plan (chat first):

| Phase | Version | Milestone outcome | Acceptance example | Depends on | Verify |
|---|---|---|---|---|---|
| 2 | 1.4 | Preferences data model and API | User can read/update channel choices; invalid channel rejected | — | API tests + schema doc |
| 2 | 1.4 | Preferences settings UI | Toggles persist after reload; accessible labels | API | UI test + screenshot |
| 2 | 1.4 | Delivery honors preferences | Disabled channel not sent; audit shows reason | both | integration test matrix |
| 2 | 1.4 | Rollout and rollback | Migration verified on staging; rollback steps tested | all | test + deployment report |

4. On confirmation, create the requirement/spec doc first, then milestones with `phaseNumber:2`, `version:"1.4"`, descriptions containing scope and `- [ ]` criteria. Use `suggest_assignees` with skills such as backend/UI only if team info exists; otherwise leave unassigned and state that.
5. Read back with `list_milestones`/`get_milestone`, link the spec via `link_document`. Report any pending approval. No task, sprint or phase entity was created; 2 and 1.4 are labels.
