# Example — create an internal architecture diagram from the recorded project brief

## User request

"Turn the order-platform brief in Handoff into an architecture diagram so the team can see how checkout, the API, Postgres, the job queue and the worker fit together. Keep it internal for now."

## Preflight reads

The session's scopes are known from an earlier `get_agent_context`: `read` and `write`, planning writes automatic. (Call `get_agent_context` yourself when scopes or approval mode are unknown.)

Find the project and check that no matching diagram exists yet:

```json
{ "tool": "list_projects", "arguments": { "search": "order platform", "limit": 10 } }
```

Expected: `items` contains `{ "id": "prj_8f2k1m", "name": "Order Platform", ... }`.

```json
{ "tool": "list_documents", "arguments": { "projectId": "prj_8f2k1m", "search": "order platform", "pageSize": 20 } }
```

Expected: one brief document `doc_2v9k7c`, title "Order Platform Brief". Read it with `get_document({ "projectId": "prj_8f2k1m", "documentId": "doc_2v9k7c" })`. The brief says: browser client calls an API gateway; gateway writes orders to Postgres and publishes jobs to a queue; a worker consumes jobs and calls an external payment provider over HTTPS.

```json
{ "tool": "list_diagrams", "arguments": { "projectId": "prj_8f2k1m", "search": "order platform", "pageSize": 20 } }
```

Expected: `{ "items": [], "total": 0, "hasMore": false }` — no duplicate exists.

## Runtime discovery (authoritative)

```json
{ "tool": "get_diagram_catalog", "arguments": {} }
```

Expected fields used here: `kinds`, `tones` (`neutral`, `info`, `success`, `warning`, `danger`, `teal`, `purple`, `lime`), `icons`, `edge` enum lists, `layout.directions`, `limits`.

```json
{ "tool": "list_diagram_shapes", "arguments": { "group": "architecture", "limit": 200 } }
```

Expected: shapes include `service`, `gateway`, `queue`, `worker`, `cylinder` (basic group from the template), `external`. The exact ids and defaults come from this response, not from memory. The snippet below uses shape ids verified in the diagram catalog source (`service`, `gateway`, `cylinder`, `queue`, `worker`, `external`); if the live list differs, use the live ids.

```json
{ "tool": "get_diagram_template", "arguments": { "kind": "architecture" } }
```

Expected: `snapshot.nodes` uses `service`, `gateway`, `cylinder` ("Postgres", icon `database`) and `queue`; `snapshot.edges` uses `{ "label": "HTTPS" }` and unlabeled solid edges. We follow that canonical usage but add labels for every connection.

## Plan (kept in the diagram task record)

- Nodes: `client` (`actor`, label "Browser client", tone `info`, icon `user`), `gateway` (`gateway`, label "API gateway", tone `success`, icon `globe`), `postgres` (`cylinder`, label "Postgres", tone `warning`, icon `database`), `queue` (`queue`, label "Job queue", tone `neutral`, icon `list`), `worker` (`worker`, label "Order worker", tone `info`, icon `settings`), `payments` (`external`, label "Payment provider", tone `neutral`, icon `cloud`).
- Edges: `client→gateway` labeled "HTTPS"; `gateway→postgres` labeled "write orders" (`marker: "arrow"`); `gateway→queue` labeled "enqueue job" (`routing: "step"`); `queue→worker` labeled "consume"; `worker→payments` labeled "charge card" (`style: "dashed"`, `routing: "step"`).
- Visibility: `internal`. Layout: `LR`, `nodeSpacing: 60`, `rankSpacing: 120`.

## Create

```json
{
  "tool": "create_diagram",
  "arguments": {
    "projectId": "prj_8f2k1m",
    "title": "Order platform architecture",
    "kind": "architecture",
    "visibility": "internal",
    "nodes": [
      { "id": "client", "data": { "shape": "actor", "label": "Browser client", "tone": "info", "icon": "user" } },
      { "id": "gateway", "data": { "shape": "gateway", "label": "API gateway", "tone": "success", "icon": "globe" } },
      { "id": "postgres", "data": { "shape": "cylinder", "label": "Postgres", "tone": "warning", "icon": "database" } },
      { "id": "queue", "data": { "shape": "queue", "label": "Job queue", "tone": "neutral", "icon": "list" } },
      { "id": "worker", "data": { "shape": "worker", "label": "Order worker", "tone": "info", "icon": "settings" } },
      { "id": "payments", "data": { "shape": "external", "label": "Payment provider", "tone": "neutral", "icon": "cloud" } }
    ],
    "edges": [
      { "id": "e-client-gateway", "source": "client", "target": "gateway", "data": { "label": "HTTPS" } },
      { "id": "e-gateway-db", "source": "gateway", "target": "postgres", "data": { "label": "write orders", "marker": "arrow" } },
      { "id": "e-gateway-queue", "source": "gateway", "target": "queue", "data": { "label": "enqueue job", "routing": "step" } },
      { "id": "e-queue-worker", "source": "queue", "target": "worker", "data": { "label": "consume" } },
      { "id": "e-worker-pay", "source": "worker", "target": "payments", "data": { "label": "charge card", "style": "dashed", "routing": "step" } }
    ],
    "autoLayout": { "direction": "LR", "nodeSpacing": 60, "rankSpacing": 120 },
    "clientNonce": "diag-order-arch-create-01"
  }
}
```

Expected result shape (only this counts as created):

```json
{
  "status": "executed",
  "proposalId": "prp_9c1x",
  "summary": "Created the architecture diagram \"Order platform architecture\" with 6 nodes and 5 edges.",
  "data": {
    "diagramId": "dgm_3n7q2w",
    "title": "Order platform architecture",
    "kind": "architecture",
    "visibility": "internal",
    "updatedAt": "2026-12-15T10:42:11.000Z",
    "nodeCount": 6,
    "edgeCount": 5
  }
}
```

## Validation read

```json
{ "tool": "get_diagram", "arguments": { "projectId": "prj_8f2k1m", "diagramId": "dgm_3n7q2w" } }
```

Check: `diagram.title == "Order platform architecture"`, `kind == "architecture"`, `visibility == "internal"`, `archivedAt == null`, `meta.kind == "architecture"`, `totals == { "nodes": 6, "edges": 5 }`, six nodes with distinct x/y positions from layout, every edge source/target present, `viewer.canWrite == true`, `page.nodeHasMore == false`, `page.edgeHasMore == false`. Save `updatedAt` for later edits.

Report: diagram created internally, six nodes and five labeled edges validated; clients cannot see it yet; no export file exists.

## Failure branch

If the create response is `{ "status": "pending", "proposalId": "prp_9c1x", "summary": "This action is waiting for the person to approve it in Handoff.", "expiresAt": "..." }`:

1. Do **not** call `create_diagram` again and do **not** claim the diagram exists.
2. Tell the user the "Order platform architecture" diagram is awaiting approval in Handoff and give `proposalId`.
3. Stop. Only after the person approves does the action execute; if they ask you to check, use `list_diagrams` with `search: "Order platform architecture"` — do not reuse the nonce for a different request.

If `create_diagram` returns `throttled: true` with `retryAfterMs: 15000`, wait the advised interval and retry the identical call with the same nonce `diag-order-arch-create-01`. If validation rejects a shape id, call `list_diagram_shapes` again, correct the id and submit once with a new nonce (`diag-order-arch-create-02`).

## Readability gate

After the final read-back, check every node label is a 1–4 word name, every edge label is a short verb/protocol, and ordinary nodes keep normal dimensions instead of paragraph-sized boxes. A graph can pass schema validation and still be unreadable. Report that visual inspection still belongs to a person in the app.
