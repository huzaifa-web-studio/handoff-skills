# Example: documenting an existing project

**User:** "Clean up the docs for the checkout project and add a setup guide."

1. `get_agent_context` → `read`, `write` available; content writes may need confirmation.
2. `list_projects` with `{"search":"checkout"}` → `prj_chk`.
3. `list_documents` with `{"projectId":"prj_chk","pageSize":50}` → existing `doc_brief` (requirement, shared) and `doc_notes`.
4. `get_document` for both. The brief is current; notes contains scattered setup steps.
5. Route to `technical-documentation` to shape a setup guide and `documentation-maintenance` to rewrite notes carefully.
6. `create_document`:

```json
{"projectId":"prj_chk","title":"Checkout local setup","kind":"reference","visibility":"internal","markdown":"# Checkout local setup\n\n## Prerequisites\n...","clientNonce":"chk-setup-20261215-01"}
```
7. If executed, read it back, then `link_document` with `{"projectId":"prj_chk","documentId":"<new id>","milestoneId":"mil_setup","clientNonce":"chk-link-20261215-01"}` and verify with `get_milestone`.
8. Report the created doc and that `doc_notes` was not modified unless separately approved. Do not delete it; no delete exists.
