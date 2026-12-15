# Example: create a checkout architecture overview

**Request:** "Add an architecture diagram for checkout to project Shop."

1. `list_projects` search "Shop" → `prj_shop`. `list_diagrams` search "checkout" → none.
2. Call `get_diagram_catalog`; it confirms kinds, tones, edge styles and workflow. `get_diagram_template` `{"kind":"architecture"}` shows canonical data. `list_diagram_shapes` with `{"group":"architecture"}` verifies shapes including `service`, `gateway`, `queue`, `cylinder`.
3. Call `create_diagram`:

```json
{
  "projectId":"prj_shop","title":"Checkout architecture","kind":"architecture","visibility":"internal",
  "nodes":[
    {"id":"web","data":{"shape":"service","label":"Web app","tone":"info"}},
    {"id":"api","data":{"shape":"gateway","label":"Checkout API","tone":"success"}},
    {"id":"queue","data":{"shape":"queue","label":"Order events","tone":"warning"}},
    {"id":"db","data":{"shape":"cylinder","label":"Orders DB","tone":"neutral"}}
  ],
  "edges":[
    {"id":"e1","source":"web","target":"api","data":{"label":"HTTPS","marker":"arrow"}},
    {"id":"e2","source":"api","target":"queue","data":{"label":"publishes","style":"dashed","marker":"arrow"}},
    {"id":"e3","source":"api","target":"db","data":{"label":"reads/writes","marker":"arrow"}}
  ],
  "autoLayout":{"direction":"LR"},
  "clientNonce":"checkout-arch-20261215-01"
}
```
4. If `executed`, call `get_diagram` and verify four nodes, three edges and metadata. If `approval_required` or `pending`, stop and report awaiting confirmation; do not call again with a new nonce.
5. Never claim an export file exists.

## Readability check before this call

Every label above is 1–3 words. No ordinary node has `width` or `height`, so the renderer's readable default size applies. If a label starts looking like `POST /orders -> write order row and publish event`, stop: the correct label is `Create order` and the detail belongs in the architecture document.
