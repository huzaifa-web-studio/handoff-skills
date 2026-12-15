# Example: making the approved brief the primary requirement

1. `get_milestone` for `prj_x/mil_auth` returns linked docs: `doc_notes` only, no primary.
2. `list_documents` search `"auth"` returns `doc_brief` (requirement, shared) and `doc_notes` (note, internal).
3. `link_document`:
```json
{"projectId":"prj_x","documentId":"doc_brief","milestoneId":"mil_auth","isPrimary":true,"clientNonce":"auth-primary-20261215-01"}
```
4. On `executed`, call `get_milestone` and confirm `doc_brief` is linked as primary. Keep `doc_notes` linked as supporting internal context.
5. If `doc_brief` were internal, stop and explain that a client would not be able to read it; ask whether to make a shared requirement or adjust visibility.

Unlink is only for correcting a relation:
```json
{"projectId":"prj_x","documentId":"doc_wrong","milestoneId":"mil_auth","clientNonce":"auth-unlink-20261215-01"}
```
The wrong document still exists.
