# Example: create an import milestone and tick accepted criterion

**User:** "Add a milestone for CSV import in Orbit, with data validation and a preview step. Priya should own it if her workload allows."

1. `list_milestones` search "CSV" → none. `list_milestone_facets` → phases [1,2], versions ["1.3","1.4"], tag catalog.
2. `list_members` confirms Priya is a backend-capable member; `suggest_assignees` with `{"projectId":"prj_orbit","skills":["backend"],"text":"CSV import validation preview","limit":5}` ranks a user with reasons. If unavailable/unknown, do not assign; explain.
3. `create_milestone`:

```json
{
  "projectId":"prj_orbit","title":"CSV import with validation and preview",
  "phaseNumber":2,"version":"1.4","assigneeUserIds":["usr_priya"],
  "description":"## Outcome\nUsers can upload a CSV, preview mapped rows and import valid data.\n\n## Scope\n- In: parsing, validation, preview, error report.\n- Out: automatic column mapping.\n\n## Acceptance criteria\n- [ ] Invalid rows are reported with row number and field\n- [ ] Preview shows first 20 mapped rows before import\n- [ ] Successful import is idempotent for the same file id\n\n## Dependencies\nRequires account import permissions from `M-12`.\n\n## Verification\nUnit and integration tests listed in the test report.",
  "clientNonce":"orbit-csv-milestone-20261215-01"
}
```
4. On executed, `get_milestone` returns ids/updatedAt. Keep checklist ids.
5. Later, evidence from an actual test report supports criterion 1. Call `toggle_checklist` with that id, `checked:true`, fresh nonce, then read back. Do not tick others without evidence.
6. Blocked later: `update_milestone` with `status:"blocked"`, `statusNote:"Waiting on storage quota decision from admin"`, `expectedUpdatedAt` from the latest read.
