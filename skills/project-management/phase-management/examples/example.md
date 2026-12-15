# Example: define Phase 2 hardening for Orbit

**User:** "Group the remaining milestones into a hardening phase before launch."

1. `list_milestone_facets` → phases [1,2,3], versions ["1.4"]. `list_milestones` with `{"projectId":"prj_orbit","status":"all","pageSize":50}` shows milestones across phases. Two unphased? None; phase 3 has release prep, phase 2 ends with core features.
2. Create a "Phase plan" doc via `create_document` (internal, kind note/reference) with goals and exit criteria for the hardening stage (performance, security, migration rehearsal, support runbook). Use phaseNumber 2 or 3 consistently with existing numbering, not a new invented entity.
3. For each milestone that belongs in the hardening phase, call `update_milestone` with full current context including `{"phaseNumber":3,"expectedUpdatedAt":"<from get_milestone>"}` and separate nonces. Verify via `list_milestones` filter `phaseNumbers:[3]`.
4. Report: phase 3 label now lists the milestones; goals live in the doc; phase completion is not separately stored and will be judged from exit criteria and milestone evidence.
