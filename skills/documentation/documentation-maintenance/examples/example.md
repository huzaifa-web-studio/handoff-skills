# Example: update a setup guide after a runtime change

**User:** "We moved from Node 20 to Node 22. Update the setup guide."

1. `get_document` with `{"projectId":"prj_bill","documentId":"doc_setup"}` returns markdown and `updatedAt: "2026-12-10T10:00:00.000Z"`.
2. Only the Prerequisites section mentions Node. Keep the rest exactly.
3. Call:

```json
{
  "projectId":"prj_bill","documentId":"doc_setup",
  "markdown":"<complete old body with only Node 20 replaced by Node 22>",
  "expectedUpdatedAt":"2026-12-10T10:00:00.000Z",
  "clientNonce":"setup-node22-20261215-01"
}
```
4. If `executed`, call `get_document` and confirm Node 22 and all other sections survived. If another author updated the doc, update returns stale; read the newer body, reapply the Node change and retry with the new timestamp and a new nonce.

Report exactly what changed. Do not claim the guide's commands were executed.
