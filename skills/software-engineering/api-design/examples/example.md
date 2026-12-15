# Example: design notification preferences API

**User:** "Write the API spec for notification preferences."

1. `list_projects` → `prj_orbit`; `list_documents` search "notification" finds `doc_prefs_spec` (requirement) and a previous discussion. `get_document` reads scope: per-channel email/SMS/in-app choices, user-owned only.
2. Draft contract: `GET /me/notification-preferences` returns channel booleans and updatedAt; `PUT` replaces choices with expectedUpdatedAt; auth is the caller's session; unknown channel is 422 with field detail; stale write is 409.
3. Create internal `reference` doc via `create_document` with operations table, JSON examples using placeholder IDs, error catalog and open question: SMS provider availability. Link to the feature milestone using `link_document` after creation.
4. If the contract adds an unplanned channel or breaks existing field names, create a change request via `create_change_request` rather than changing the agreed scope silently. Read back with `get_document` and report the spec as proposed, not implemented.
