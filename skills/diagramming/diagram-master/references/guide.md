# Diagram master reference

Verified against the Ultra Handoff MCP diagram source on 2026-12-15. Volatile catalog values (shape ids, icons, default labels) must still be read at runtime with `get_diagram_catalog`, `list_diagram_shapes` and `get_diagram_template`.

## 1. Companion routing

| Request pattern | Lead skill | Add when needed |
|---|---|---|
| "Create a diagram for …" / "draw …" where no diagram exists | `diagram-creation` | `diagram-types` to pick kind and shapes; `diagramming-best-practices` for layout and review |
| "Add / rename / remove / relabel / reconnect … in the existing diagram" | `diagram-editing` | `diagramming-best-practices` for layout |
| "Change title / kind / visibility" / "archive / restore" | `diagram-editing` (or this skill for a one-step metadata request) | — |
| "Which type of diagram should we use?" / "model a user journey, ERD, sequence, data flow, deployment" | `diagram-types` | `diagram-creation` or `diagram-editing` once the type is chosen |
| "Review this diagram" / "make it readable" / "is this safe to share?" | `diagramming-best-practices` | `diagram-editing` to apply fixes |
| "Export PNG/SVG/PDF", "import a Draw.io file", "delete this diagram" | this skill | None — capability boundary answer only |

When a companion is not installed, follow this skill's workflow and enumerate the exact allowed tool calls rather than inventing helpers.

## 2. Diagram tool inventory and access model

Twelve diagram tools are registered:

- Discovery: `get_diagram_catalog`, `get_diagram_template`, `list_diagram_shapes`
- Project library: `list_diagrams`
- Graph read: `get_diagram`
- Writes: `create_diagram`, `update_diagram`, `set_diagram_graph`, `edit_diagram`, `layout_diagram`
- Lifecycle: `archive_diagram`, `restore_diagram`

Access boundaries verified in source:

- Reads require `read` scope and project access. Internal diagrams are hidden from clients; `shared` diagrams are readable by project clients. A hidden diagram returns not found.
- Graph/metadata writes require `write` scope, a non-archived project, and a staff-capable project role. Archived diagrams fail with "Restore it before editing."
- Archive/restore additionally require project owner or admin (`canArchive` in the viewer).
- Every diagram in the library carries `viewer: { canWrite, canArchive, canSeeInternal, archived }`; use it to decide whether to offer a write rather than attempting one you know is forbidden.
- Planning writes may run automatically or enter confirmation. The result is one of: `executed` (with `proposalId`, `summary`, and for most writes `data`), `pending` (waiting for a human), `stale` (target changed; re-read), `failed` (summary explains refusal), or a throttle payload `{ throttled: true, reason, retryAfterMs, remaining, hint }`. Schema validation refusals can also arrive as `isError: true` tool results before a proposal is created.

## 3. Lifecycle matrix

| Goal | Tool sequence | Critical rule |
|---|---|---|
| List library | `list_diagrams` | Active only unless `archived: true`; clients see only `shared`; default `pageSize` 20, max 50 |
| Read one graph | `get_diagram` | Defaults 20 nodes / 40 edges; page with `nodeHasMore` / `edgeHasMore`; use `nodeIds` / `edgeIds` for targeted fetches (max 200 ids, 80 chars each) |
| Create from starter | `get_diagram_template(kind)` → `create_diagram(..., kind, useTemplate: true)` | `useTemplate` ignored when `nodes`, `edges` or `meta` is supplied |
| Create complete graph | discovery reads → `create_diagram(..., nodes, edges, autoLayout)` | Max 600 nodes / 1200 edges; unique node and edge ids; every edge source/target must exist |
| Create then extend | `create_diagram` empty → `edit_diagram` batches | Good for large graphs or staged approval |
| Local edit | `get_diagram` → `edit_diagram` with `expectedUpdatedAt` | Node/edge data merges by default; `removeNodeIds` also drops incident edges |
| Full replacement | complete `get_diagram` paging → `set_diagram_graph` with all kept elements | Destructive: omitted elements are deleted from the graph; not resource deletion |
| Metadata | `get_diagram` → `update_diagram` with `expectedUpdatedAt` | Only `title`, `kind`, `visibility`; changing `kind` also updates graph `meta.kind` |
| Auto layout | `layout_diagram` or `autoLayout` on create/edit | Overwrites positions of targeted nodes; subset via `nodeIds` leaves others in place |
| Archive | `archive_diagram` | Owner/admin; leaves active library; graph/history stay; read-only |
| Restore | `restore_diagram` | Owner/admin; returns to active library and editable state |
| Delete / export / import | none | No registered tool performs these; do not fabricate |

## 4. Result shapes to expect

Write outcome:

```json
{
  "status": "executed",
  "proposalId": "prp_01",
  "summary": "Created the architecture diagram \"Order platform\" with 5 nodes and 4 edges.",
  "data": {
    "diagramId": "dgm_3n7q2w",
    "title": "Order platform",
    "kind": "architecture",
    "visibility": "internal",
    "updatedAt": "2026-12-15T10:42:11.000Z",
    "nodeCount": 5,
    "edgeCount": 4
  }
}
```

`edit_diagram` and `set_diagram_graph` data also include `changed`; `layout_diagram` data includes `diagramId`, `title`, `updatedAt`, `nodeCount`, `edgeCount`, `changed`. `archive_diagram` / `restore_diagram` data includes `{ diagramId, archived }`. `create_diagram` returns a new opaque `diagramId` in `data`.

Read shape highlights from `get_diagram`:

- `diagram`: id, projectId, title, kind, visibility, archivedAt, timestamps, creator/updater names.
- `viewer`: capabilities listed above.
- `meta`: `{ kind, grid, snap }`.
- `totals`: full counts; `returned`: counts in this response.
- `nodes[]`: `{ id, type: "diagram", x, y, width?, height?, data }`; `data` includes `shape`, `label`, `tone`, optional `icon`, `text`, `fields`, custom keys.
- `edges[]`: `{ id, type: "diagram", source, target, sourceHandle?, targetHandle?, data }`; `data` includes optional `label`, `cardinality`, `style`, `routing`, `marker`, custom keys.
- `page`: `{ nodeOffset, nodeLimit, nodeHasMore, nextNodeOffset, edgeOffset, edgeLimit, edgeHasMore, nextEdgeOffset }`.
- `missingNodeIds` / `missingEdgeIds` appear when requested ids do not exist.

`get_diagram_template` returns `{ kind, snapshot: { nodes, edges, meta: { kind, grid, snap } } }`.

`list_diagram_shapes` returns `{ total, offset, limit, hasMore, shapes[] }` where each shape has `shape`, `label`, `group`, `defaults` (sample label, tone, icon and sample fields; only shape/tone/icon/label defaults are auto-filled when omitted, sample fields are not).

## 5. Capability boundary language

Use direct wording:

- **Export:** "Handoff's MCP tools do not export a diagram to PNG, SVG or PDF. The graph can be read and edited through Handoff; if you need a file, use the Handoff web app outside MCP."
- **Import:** "There is no import tool and no external-file ingestion for diagrams. I can create the same graph from a description you give me, but I will not claim to have parsed a file."
- **Delete:** "Diagrams cannot be deleted. I can archive it (owner/admin only), which hides it from the active library and keeps the history; restore brings it back."
- **Client sharing:** "Setting visibility to `shared` makes the whole diagram visible to clients on the project. I will keep it `internal` unless you confirm the content and audience."

## 6. Failure playbook

| Response / error | Meaning | Next action |
|---|---|---|
| `status: "pending"` or `approval_required` | A person must approve in the client or Handoff approval inbox | Report `proposalId` and summary; do not resubmit; reuse nonce only for an identical retry after approval |
| `throttled: true` | Rate/busy/quota backpressure with `retryAfterMs` | Wait the interval, retry same call/nonce; if quota, tell user |
| `status: "stale"` | `expectedUpdatedAt` no longer matches because someone changed the diagram | Fresh `get_diagram`, reconcile human change, re-plan, new nonce + fresh timestamp |
| "is not a renderer shape" | Node `data.shape` invalid | `list_diagram_shapes` (optionally `search`), use returned id |
| tone/icon/edge enum error | Invalid enum | `get_diagram_catalog`, use returned value |
| "unknown node id … to remove/update" | Id not in current graph or read was paged/incomplete | Paged full read or `nodeIds` fetch; use real ids |
| "Node … already exists" | Adding an id already present | Use `updateNodes` or choose a new id |
| "references unknown node" | Edge endpoint absent or removed in same batch | Add node first or include in `addNodes`; fix edge |
| "archived. Restore it before editing." | Diagram archived | `restore_diagram` if owner/admin; otherwise report |
| Forbidden / not found | Missing role, internal visibility hidden from client, or wrong project | Report access boundary; do not work around |

## 7. Handoff report skeleton

1. What was asked and what was done (or why no write happened).
2. Project and diagram ids, title, kind, visibility, current `updatedAt`.
3. Validation evidence: read-back counts, changed ids, page completeness.
4. Pending approvals or external steps (web app export, owner/admin archive, human approval).
5. Unsupported requests stated plainly.

## Readable diagram contract

- Labels are names, not descriptions: node labels 1–4 words / ~32 chars; edge labels 1–3 words / ~24 chars; no newlines, code, URLs or paragraphs.
- Put technical detail in linked documents or entity/class fields, not in labels.
- Omit ordinary node `width`/`height`; expect roughly 160–260 × 56–96 px. Resize only containers/wireframes/participants where size has meaning.
- Do not use frame/container/swimlane as generic steps. Their defaults are large grouping surfaces.
- Keep overview diagrams to 5–12 nodes (max ~15); split instead of creating a dense wall.
- A read-back can verify data, not visual quality. Ask a person to inspect the rendered diagram when layout/appearance matters.
