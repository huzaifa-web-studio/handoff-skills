# Example: design notification preferences storage

**User:** "Design the database change for notification preferences."

1. `list_documents` search "preferences" finds the API spec; `list_diagrams` search "ERD" may find existing schema map; read docs. `get_diagram_catalog` + `get_diagram_template` `{"kind":"erd"}` + `list_diagram_shapes` verify entity shape/fields.
2. Model: `notification_preference` with composite uniqueness `(user_id, channel)`, boolean `enabled`, `updated_at`; FK to user with cascade only if account deletion semantics require (state assumption); check constraint on known channels for fixed enum or reference table if dynamic.
3. Migration milestone scope: add table (expand), backfill defaults only if product requires, deploy code, verify counts and API round-trip, remove old column only in a later release (contract).
4. Create spec doc via `create_document`; create ERD via `create_diagram` after catalog, using verified `entity` shape and relation edge with cardinality; link spec to milestone. Read both back. Do not claim the migration ran; add a checklist item for actual external verification evidence.
