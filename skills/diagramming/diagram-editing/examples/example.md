# Example: add a cache and rename the API node

1. `get_diagram` with `{"projectId":"prj_shop","diagramId":"dia_checkout","nodeLimit":200,"edgeLimit":400}` returns 4 nodes, 3 edges, `updatedAt:"2026-12-12T09:00:00.000Z"`, no more pages.
2. `edit_diagram`:

```json
{
  "projectId":"prj_shop","diagramId":"dia_checkout",
  "updateNodes":[{"id":"api","data":{"label":"Checkout API v2"}}],
  "addNodes":[{"id":"cache","data":{"shape":"cache","label":"Redis","tone":"warning"}}],
  "addEdges":[{"id":"e4","source":"api","target":"cache","data":{"label":"reads/writes","style":"dashed","marker":"arrow"}}],
  "autoLayout":{"direction":"LR"},
  "expectedUpdatedAt":"2026-12-12T09:00:00.000Z",
  "clientNonce":"checkout-edit-20261215-01"
}
```
3. If `executed`, call `get_diagram` again and confirm the API label changed, other data keys such as shape/tone survived, cache exists and e4 connects to it. Use the new `updatedAt` for any next edit.
4. If stale: re-read, reapply only the intended delta, generate a new nonce and use the new timestamp. If pending approval: stop and report.

To retire the diagram, call `archive_diagram` with a nonce; it becomes read-only and can be restored with `restore_diagram`. Do not call any delete tool.

## Readability check during edits

Before editing, scan labels and sizes. Long implementation sentences become short noun phrases; ordinary nodes with 500–600 px dimensions are reduced to the normal default unless they are containers or wireframes. Do not make a box larger to fit a paragraph—shorten the label and link the detail elsewhere.
