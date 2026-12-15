# Example: scope version 1.4

**User:** "Put the CSV import and preferences work into version 1.4 and tell me if it's ready to release."

1. `list_milestone_facets` → versions ["1.3","1.4"]. `list_milestones` with `{"projectId":"prj_orbit","versions":["1.4"],"status":"all","pageSize":50}` returns one milestone. Also read `mil_csv` and `mil_prefs` details.
2. Confirm user wants both added. Create/update version plan doc via `create_document` listing the three ids, readiness criteria and open risks.
3. For each missing milestone, call `update_milestone` with `version:"1.4"` and latest `expectedUpdatedAt` (do not send description unless changing it), separate nonce. On executed, verify via `list_milestones` versions filter. Report pending ones.
4. Readiness: `get_milestone` shows `mil_prefs` is ready but `mil_csv` is in_testing with two unchecked criteria and no test document. Answer: "Version 1.4 is not ready to release yet; CSV import verification is incomplete." Do not say released. The label is only planning metadata and MCP cannot deploy.
