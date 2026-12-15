# Software Architecture — Detailed Guide

## 1. What good architecture records contain

An architecture record in Ultra Handoff should let a new engineer or a client answer:
1. What are the system's main parts and responsibilities?
2. How does data move between them, including external services and trust boundaries?
3. Which quality attributes drive the design, and how will each be measured?
4. Which decisions were made, what alternatives were rejected, and what consequences follow?
5. What is known, what is assumed, and what is still unverified?

If the project is small (one app, one database, one deploy target), prefer one short `reference` document and one `architecture` diagram. Do not create a document per component or a milestone per layer.

## 2. Evidence boundary

Ultra Handoff MCP can read and write project records only. It cannot:
- inspect source code, infrastructure as code, cloud consoles or package manifests;
- run load tests, vulnerability scanners or dependency audits;
- deploy or read logs.

When a local repository or terminal is available outside MCP, inspect it and cite concrete paths, versions or command output. When it is not, ask for the relevant material or mark the statement `assumed` / `not verified`.

Never phrase "the system uses Redis" when you mean "we propose Redis". Use a status column: `existing`, `planned`, `assumed`.

## 3. Diagram authoring in Handoff

### Runtime discovery
Before any diagram write:
- `get_diagram_catalog` returns kinds, shape groups, tones, icon keys, edge styles/routing/markers, layout directions and graph limits.
- `list_diagram_shapes` returns actual shape ids and default data; filter by `group` (`basic`, `flowchart`, `database`, `uml`, `architecture`, `wireframe`, `mindmap`, `containers`) or `search`.
- `get_diagram_template` with `kind` returns a canonical starter graph (for example `architecture`, `sequence`, `erd`).

Do not hardcode a shape id from memory; the catalog is authoritative and may evolve.

### Node and edge shape
Each node: `{ "id": "web", "data": { "shape": "<from catalog>", "label": "Web app", "tone": "info", "icon": "globe" } }`. Positions and sizes can be omitted; `autoLayout: true` arranges them with dagre.

Each edge: `{ "id": "a1", "source": "web", "target": "gateway", "data": { "label": "HTTPS" } }`. Optional edge data: `label`, `cardinality` (e.g. `1:N`), `style` (`solid`/`dashed`/`dotted`), `routing` (`curved`/`step`/`straight`), `marker` (`arrow`/`triangle`/`diamond`/`crow`/`none`).

Limits: 600 nodes, 1200 edges. `get_diagram` pages nodes and edges (default 20 nodes / 40 edges); follow `page.nodeHasMore` / `page.edgeHasMore` with `nodeOffset` / `edgeOffset`.

### Editing safely
- Small change: `get_diagram` → `edit_diagram` with `expectedUpdatedAt`, using `addNodes`, `updateNodes`, `addEdges`, etc. Node/edge data merges by default; `dataMode: "replace"` replaces a data object.
- Full rewrite: `set_diagram_graph` is destructive to elements not in the new arrays; only use when intentionally replacing the graph.
- Layout: `layout_diagram` supports `LR`, `TB`, `RL`, `BT` and overwrites selected node positions.
- Visibility: `internal` is staff-only; `shared` is visible to clients. Set deliberately at create or via `update_diagram`.

The MCP has no diagram image export or file import. Describe and share diagrams inside Handoff; do not promise PNG/SVG export.

## 4. Non-functional requirements (NFR) table

For each relevant attribute write a row with: attribute, target, measurement method, environment, owner/status.

Common attributes and example measurable statements:
- **Performance:** "p95 booking creation < 800 ms at 50 concurrent users, measured against staging via k6 scenario X (planned, not run)."
- **Availability:** "99.5% monthly uptime target; single region accepted; no failover required for MVP (assumption)."
- **Security/privacy:** "Payment card data never touches our servers; hosted checkout redirect; TLS everywhere; see security-review."
- **Scalability:** "Support 20k bookings/month; architected for read replica later, no sharding at launch."
- **Recoverability:** "RPO 24h, RTO 4h via managed daily backups; restore procedure untested."
- **Accessibility:** "WCAG 2.2 AA for booking flow; external audit not scheduled."
- **Maintainability/operability:** "One deployable service; structured logs; health endpoint; alert on 5xx rate > 2% for 5 min."
- **Cost:** "Monthly infra under $X assumed, verified only after first bill."

If the user has not given targets, mark them as proposed assumptions and ask only where the number changes architecture (for example multi-region vs single-region).

## 5. ADR block schema

Use inside the architecture document, or as a standalone note for big decisions:

```markdown
### ADR-001: Single managed Postgres for booking data
- Status: proposed | accepted-by-team | superseded (never claim client acceptance without evidence)
- Date: 2026-12-15
- Context: MVP, single shop, low write volume, small team.
- Options: (A) managed Postgres; (B) serverless KV; (C) file-based store.
- Decision: A — needs relational constraints for booking overlap prevention.
- Consequences: + transactions/exclusion constraints; − managed cost; migration path documented.
- Verification: planned migration test in staging; not run.
```

Record a decision comment on the relevant milestone with `create_comment` only when a milestone reader needs it; avoid duplicating the full ADR in chat and comment.

## 6. Environments and configuration names

When architecture introduces configuration:
1. `list_environments` to see existing environment ids/names.
2. `list_environment_keys` per environment to avoid duplicates; note that keys return names, notes, `restricted` and whether a value is set — never values.
3. `create_environment_variable` with `key`, `note`, `restricted` (use `true` for secrets). Do not pass or request a value; a person sets it in Handoff.
4. `create_environment` exists but is admin/owner-only; if it fails on permissions, ask an admin.

Use `$KEY` chips in markdown (e.g. `$DATABASE_URL`) rather than literal values.

## 7. Milestones and linking

- Link architecture docs to the owning milestone with `link_document` (`isPrimary` only if it is the milestone's primary shared requirement/specification).
- Only `- [ ]` lines in a milestone `description` are tracked checklists. After creating a milestone, get item ids from `get_milestone` and tick with `toggle_checklist`.
- Architecture tasks should be outcome-sized. Example milestones: "Walking skeleton deployed to staging" (if deploy exists outside MCP), "Booking conflict prevention with DB constraint", not "Create database layer".
- If architecture changes agreed scope or a locked milestone, use `create_change_request` and wait for a recorded decision before editing scope.

## 8. Concurrency, verification and failure edge cases

- Capture `updatedAt` from `get_document`/`get_diagram` immediately before update and pass `expectedUpdatedAt`.
- A stale conflict is information: re-read, merge, and tell the user what changed.
- Tool output is capped near 8,000 characters; page large diagrams and split very long documents rather than truncating silently. Document markdown max is 64,000 characters.
- If a write returns `executed`, still read back; if `approval_required` or `pending`, wait for the person and do not retry blindly with a new nonce.
- If `throttled`, honour `retryAfterMs` and reuse the same `clientNonce` only for the identical retry.
- If a required tool is missing or returns permission denied, state the exact boundary and stop; there is no alternative route or secret bypass.
