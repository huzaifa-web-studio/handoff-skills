# Example: plan a two-week iteration without inventing capacity

**User:** "Set up Sprint 12 with 80 hours of team capacity."

1. `get_agent_context`; `list_milestone_board` and `list_milestones` status todo/active → candidate milestones with estimates: A 480 min, B 960 min, C 1440 min, D 720 min. `list_milestone_facets` shows versions `1.4` and no iteration labels.
2. Explain: "Ultra Handoff has no sprint entity. I can create an iteration plan document and label selected milestones `2026-S12`. Also, 80 hours cannot be verified from MCP; I can record it as capacity you supplied on 2026-12-15."
3. Get the user's selection. Suppose A, B, D are chosen based on priorities and dependencies; C is deferred.
4. Create an internal doc "Iteration 2026-S12" via `create_document` with timebox (dates supplied), goal, manual capacity 80h (user-supplied), selected ids, estimates, review date.
5. For each selected milestone, call `update_milestone` with `version:"2026-S12"` and current `expectedUpdatedAt`, preserving description and other fields. Verify via `list_milestones` filter `versions:["2026-S12"]`. Report any pending updates.
6. At review, read status/checklists/evidence for each id. Report completed/carry-over with evidence; do not claim velocity. Ask before changing labels on carry-over items.
