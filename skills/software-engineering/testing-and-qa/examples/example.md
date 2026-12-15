# Example: verify CSV import before acceptance

**User:** "QA the CSV import milestone; the CI run already passed unit tests and testers ran the staging checks listed."

1. `get_milestone` for `prj_orbit/mil_import`: three checklist criteria, status in_testing, `updatedAt`. Evidence supplied: CI unit output (external) and staging manual results for preview and invalid-row reporting; no test for idempotency.
2. `create_document` kind `test`, visibility internal (customer data shape still to review):
```json
{"projectId":"prj_orbit","title":"CSV import verification report","kind":"test","visibility":"internal","markdown":"# CSV import verification\n\nEnvironment: staging build 2026-12-14.\n\n| Criterion | Method | Result | Evidence |\n|---|---|---|---|\n| Invalid row report | Staging upload 12 rows with 2 bad dates | Pass | Output attached by QA |\n| Preview first 20 | 35-row upload | Pass | QA screenshot |\n| Idempotent import | Not executed | Not run | Missing evidence |\n\nUnit tests: CI run externally passed per supplied output.\n\nDefects: none observed in executed checks.\n\nNot covered: idempotency under concurrent retry; large-file memory behavior.\n\nRecommendation: ready for idempotency verification, not acceptance.","milestoneId":"mil_import","clientNonce":"csv-test-report-20261215-01"}
```
3. On executed, link is already created by milestoneId; verify with get_milestone. Tick the two evidence-backed criteria using `toggle_checklist` and their ids. Do not tick idempotency.
4. Do not mark `done`. If evidence/report complete except one gap, leave in_testing or discuss with owner; a blocked verification gets `blocked` with statusNote if truly blocked. Report that the CI result came from the supplied external output, not from MCP.
