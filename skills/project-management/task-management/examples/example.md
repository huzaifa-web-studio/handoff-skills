# Example: breaking down the CSV import milestone

**User:** "Create tasks for parsing, validation, preview and idempotent import."

1. `get_milestone` for `prj_orbit/mil_import` shows existing scope empty, checklist ids. This work shares one outcome, one owner and one verification story, so keep one milestone and tell the user: "Ultra Handoff MCP has no separate task objects; I will represent these as scope sections and tracked acceptance criteria."
2. Add named scope sections with `create_scope_entry` (one nonce each):
```json
{"projectId":"prj_orbit","milestoneId":"mil_import","title":"CSV validation rules","markdown":"Objective: reject invalid rows with row number and field.\n\nScope: required headers, date formats, max row count.\n\nTechnical notes: validate on the server before preview.","clientNonce":"import-scope-validation-20261215-01"}
```
Repeat for parsing/preview/import-idempotency, but avoid duplicating the same acceptance text.
3. Ensure milestone acceptance `- [ ]` lines cover outcomes (invalid row report, preview first 20 rows, idempotent successful import), adding them via `update_milestone` only with the complete merged description and `expectedUpdatedAt`.
4. Verify via `get_milestone`. Later tick only criteria backed by test evidence. Status is tracked at milestone level; a blocked parser is described in a comment or blocked milestone status, not a per-task status field.
