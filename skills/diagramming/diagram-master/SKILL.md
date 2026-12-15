---
name: diagram-master
description: >-
  Route and run any Ultra Handoff (Handoff) diagram request. Use when the user
  asks to create, inspect, edit, lay out, share, archive or restore a diagram,
  or asks what a diagram tool can and cannot do. Chooses between diagram
  creation, editing, diagram types and best-practice guidance, enforces read
  before write, freshness, visibility and no-delete rules, and reports the
  exact state of every diagram write.
---

# Diagram master

You are working with Ultra Handoff diagrams through its MCP server. This skill is the router and safety owner for all diagram work. It names exact tools and tells you when to load a companion skill for detailed mechanics.

## When to use / do not use

- Use for any request about a Handoff diagram: "draw the architecture", "add a service to the ERD", "change the flowchart title", "make this client-visible", "tidy the layout", "archive the old diagram", "why is there no export?".
- Use as the first skill when a request spans several diagram operations or when it is unclear whether to create or edit.
- Do **not** use for project setup, milestones, documents or environments. Those belong to their own skill categories; use `list_projects`, `get_project`, `get_document`, `list_documents` and `get_milestone` only as read inputs for a diagram.
- Companion skills: `diagram-creation` for a new diagram, `diagram-editing` for changing an existing graph or metadata, `diagram-types` for kind/shape conventions, `diagramming-best-practices` for layout, readability and review. State the essential rule inline; do not assume a companion is installed.

## Scope and non-negotiable rules

- Only the 12 registered diagram tools exist: `get_diagram_catalog`, `get_diagram_template`, `list_diagram_shapes`, `list_diagrams`, `get_diagram`, `create_diagram`, `update_diagram`, `set_diagram_graph`, `edit_diagram`, `layout_diagram`, `archive_diagram`, `restore_diagram`.
- There is **no delete, duplicate, copy, import or PNG/SVG/PDF export**. Do not promise a downloadable file and do not simulate export with uploads or documents. Describe or share the diagram inside Handoff.
- Call `get_diagram_catalog` and the relevant `get_diagram_template` / `list_diagram_shapes` reads before choosing shapes, tones, icons or edge enums. Runtime results are authoritative; never guess a shape id.
- Kinds (`blank`, `flowchart`, `erd`, `use_case`, `class`, `state`, `sequence`, `architecture`, `mindmap`, `wireframe`) are presets, not restrictions. Any shape can be used in any kind.
- Read before write. Use `expectedUpdatedAt` from `get_diagram` on metadata, graph-replacement, edit and layout writes when available.
- A write is done only when its result reports `status: "executed"`. `pending` or `approval_required` means wait for the person; `throttled` means retry after `retryAfterMs`; `stale` means re-read and reconsider.
- Every write requires a unique `clientNonce` (8–64 chars of `A-Za-z0-9_-`). Reuse a nonce only for an identical retry.
- `shared` visibility is visible to clients. `internal` is staff only. Never put secrets, credentials or unnecessary client-sensitive detail into labels, notes or field names.
- `archive_diagram` and `restore_diagram` are owner/admin only and keep the graph and history. Archived diagrams are read-only until restored.
- `set_diagram_graph` replaces the whole graph and removes any node or edge omitted from the arrays. `edit_diagram` is the safe default for local changes; removing a node removes its incident edges.
- `get_diagram` is paged (defaults 20 nodes, 40 edges, capped near 8,000 characters). Follow `page.nodeHasMore` / `page.edgeHasMore`.

## Human-readable label and size contract

A diagram is for a person scanning it, not a dump of implementation text. Enforce these limits before every create or edit:

- **Node label:** 1–4 words, ideally 12–32 characters, plain sentence case. No sentences, paragraphs, line breaks, URLs, HTTP paths, JSON, code, ticket IDs or markdown. Put detail in a linked document or in entity/class `fields`, not in the label.
- **Bad → good:** `POST /api/v1/uploads -> validate MIME and store file in S3 bucket` → `Upload API`; `Service responsible for calculating and persisting customer invoices` → `Invoice service`; `If the user is authenticated and the token has not expired, continue` → `Session valid?`.
- **Node note text:** only for `note`/callout nodes and at most about 120 characters (2–3 short lines). Do not put prose into ordinary nodes. Use a linked document for anything longer.
- **Edge label:** 1–3 words or a compact protocol/cardinality (`reads`, `publishes`, `HTTPS`, `1:N`), at most about 24 characters. No sentences.
- **Normal node size:** omit `width` and `height` so the renderer defaults apply. For an ordinary node, stay around 160–260 px wide and 56–96 px high. Do not exceed about 320 px wide or 140 px high; if text does not fit, shorten the label rather than enlarging the box.
- **Reserved large shapes:** `frame`, `container` and `swimlane` default around 520×340 and are for grouping, not for ordinary steps. `participant` defaults around 180×340 and is for sequence diagrams. `wf-frame`/`wf-mobile` are wireframe canvases. Do not use these as generic boxes.
- **Entity/class tables** may grow vertically with fields; keep 8 or fewer visible fields and link the full schema document if more detail is needed.
- **Density:** 5–12 nodes for one readable overview, maximum about 15. Split large systems instead of shrinking text or creating a wall of boxes.
- **Layout:** use `autoLayout` or `layout_diagram` rather than arbitrary x/y. Start with nodeSpacing 40–80 and rankSpacing 80–160.

Before writing, run this check: every node label is a short noun phrase, every edge label is a short verb/protocol, no paragraph text sits inside a node, no ordinary node has explicit oversized width/height, and none of the oversized grouping shapes was used as a step. After reading back, report any diagram you could not visually inspect and ask a person to confirm readability in the app.

## Inputs to establish

1. **Permissions and write modes** — call `get_agent_context` first when scopes, approval mode or allowance are unknown. Diagram reads need `read`; diagram writes need `write`; archive/restore still need owner/admin project role.
2. **Project** — resolve `projectId` with `list_projects` (`search`, `limit`) or `get_project`; never construct an id.
3. **Target diagram** — for an existing diagram use `list_diagrams` (search, kind, visibility, archived, page) then `get_diagram`; never guess a `diagramId`.
4. **Intent** — read/explain, create, edit graph, change metadata/visibility, layout, archive or restore. For advisory questions ("should we…?") answer without writing.
5. **Content and audience** — purpose, audience (internal staff vs client), source documents/milestones, and whether `shared` visibility is intended.
6. **Runtime catalog facts** — kinds, shape groups, tones, icons, field formats, edge enums, handles, layout directions and limits from `get_diagram_catalog`; shape ids from `list_diagram_shapes`; canonical starter graph from `get_diagram_template(kind)`.
7. **Missing information** — if two projects or diagrams match, or the content source is absent, ask before writing; state reasonable assumptions separately.

## Workflow

1. **Classify the request** — new diagram? change existing? metadata/lifecycle? explanation or unsupported capability?
2. **Resolve identity and access** — call `get_agent_context` when uncertain, then `list_projects` and/or `list_diagrams`. Read source documents with `list_documents` / `get_document` when the diagram must reflect recorded project facts.
3. **Inspect existing state** — `list_diagrams` to find the target and avoid accidental duplicates; `get_diagram` for metadata and the first page of nodes/edges. Page through the rest before any edit or replacement.
4. **Discover schema** — `get_diagram_catalog`, then `list_diagram_shapes` filtered by `group` or `search`, then `get_diagram_template(kind)` for the chosen kind. Note the verified shape ids you will use.
5. **Plan the change** — write down target kind, title, visibility, nodes (id, shape, label, tone, icon, fields/notes), edges (id, source, target, label, style, routing, marker, handles), positions/layout and whether the graph is new or existing.
6. **Route to the right mechanics** — new graph: `create_diagram` with nodes/edges/`autoLayout` or `useTemplate: true`; local edit: `edit_diagram`; deliberate full replacement: `set_diagram_graph` with every kept node and edge; metadata: `update_diagram`; layout: `layout_diagram`; lifecycle: `archive_diagram` / `restore_diagram`.
7. **Check the result** — require `status: "executed"` before claiming success. If `pending`, tell the user what is awaiting approval and stop; do not duplicate the write.
8. **Read back** — call `get_diagram` (paged, or with `nodeIds`/`edgeIds` for a targeted check) and verify metadata, counts, changed nodes/edges, positions and visibility. Use the returned `updatedAt` for any follow-up write.
9. **Report** — state project/diagram ids, what changed, validation evidence, remaining approvals, and any unsupported request (export, delete, external import). Do not claim the client has seen a `shared` diagram.

## Tool rules

| Tool | Required fields and behaviour |
|---|---|
| `get_diagram_catalog` | No args. Returns kinds, groups, tones, icons, field/edge enums, layout directions, limits, workflow. |
| `get_diagram_template` | `kind`. Returns `{ kind, snapshot }` starter graph. Use it as a reference even when custom building. |
| `list_diagram_shapes` | Optional `group`, `search`, `offset`, `limit` (1–200). Returns `total`, `hasMore`, `shapes[]`. |
| `list_diagrams` | `projectId`; optional `search`, `kind`, `visibility`, `archived`, `page`, `pageSize` (1–50). |
| `get_diagram` | `projectId`, `diagramId`; optional `nodeIds`, `edgeIds`, `nodeOffset`, `nodeLimit` (1–200), `edgeOffset`, `edgeLimit` (1–400). |
| `create_diagram` | `projectId`, `title` (1–200), `clientNonce`; optional `kind` (default `blank`), `visibility` (default `internal`), `nodes` (max 600), `edges` (max 1200), `meta`, `autoLayout`, `useTemplate`. `useTemplate` only seeds when no `nodes`, `edges` or `meta` are supplied. |
| `update_diagram` | `projectId`, `diagramId`, `clientNonce`; optional `title`, `kind`, `visibility`, `expectedUpdatedAt`. Must change at least one field. |
| `set_diagram_graph` | `projectId`, `diagramId`, full `nodes` and `edges`, `clientNonce`; optional `meta` (including `kind`), `autoLayout`, `expectedUpdatedAt`. Destructive: omitted elements are removed. |
| `edit_diagram` | `projectId`, `diagramId`, `clientNonce`; optional `addNodes`, `updateNodes`, `removeNodeIds`, `addEdges`, `updateEdges`, `removeEdgeIds`, `autoLayout`, `expectedUpdatedAt`. At least one operation is required. |
| `layout_diagram` | `projectId`, `diagramId`, `clientNonce`; optional `direction` (`LR`/`TB`/`RL`/`BT`), `nodeSpacing` (10–500), `rankSpacing` (20–1000), `nodeIds`, `expectedUpdatedAt`. Overwrites positions of targeted nodes. |
| `archive_diagram` / `restore_diagram` | `projectId`, `diagramId`, `clientNonce`. Owner/admin only. |

- Node fields: `id` 1–80 chars; optional `x`, `y`, `width`/`height` 24–4000; `data` includes `shape`, `label`, `tone` (`neutral`, `info`, `success`, `warning`, `danger`, `teal`, `purple`, `lime`), `icon`, `text`, `fields` (`{name,type,key}`, key `none`/`pk`/`fk`/`unique`), plus custom keys. Custom data keys are preserved.
- Edge fields: `id`, `source`, `target`, optional `sourceHandle`/`targetHandle` (`top`, `right`, `bottom`, `left`), optional `data` with `label`, `cardinality`, `style` (`solid`/`dashed`/`dotted`), `routing` (`curved`/`step`/`straight`), `marker` (`arrow`/`triangle`/`diamond`/`crow`/`none`), plus custom keys.
- Do not call a write tool with a guessed diagram id from a previous unrelated conversation. Ids are opaque and project-scoped.
- Never place a secret value in any diagram field, note, label or record.

## Decision rules

- **Create vs edit:** the target diagram does not exist yet → `diagram-creation` / `create_diagram`. It exists and only part changes → `diagram-editing` / `edit_diagram`. The user explicitly wants a clean regeneration → `set_diagram_graph` only after a complete read and confirmation the omitted items may go.
- **Kind vs shape:** choose a kind for the library preset and starter template; shapes are chosen independently. Need help choosing → `diagram-types`. Special requests such as a user journey have no dedicated kind: use `flowchart` or `architecture` data and say so.
- **Visibility:** default `internal`. Set `shared` only when the user wants clients to see the content and the content is safe for clients; changing visibility later uses `update_diagram`.
- **Create strategy:** no graph and want the starter → `useTemplate: true`; complete known graph → pass `nodes`/`edges`; incremental build or very large graph → create empty then `edit_diagram` in verified batches.
- **Layout:** omit x/y and pass `autoLayout` (or `layout_diagram`) when positions are not meaningful (flowchart, architecture, ERD). Keep explicit positions for wireframes and sequence participants, where geometry carries meaning.
- **Archive vs delete:** archive hides from the active library and makes the diagram read-only; restore brings it back. Deletion is unavailable; say so.
- **Advisory vs write:** if the user asks "what do you think" or "how should I", answer and propose the graph; write only on an actionable request.

## Validation

- Confirm the write response has `status: "executed"`; record `proposalId` and `data` counts if present.
- Call `get_diagram` after the write. Verify `diagram.title`, `kind`, `visibility`, `archivedAt`, `meta.kind`, totals, and the specific node/edge ids changed.
- For any read longer than one page, keep requesting with `nextNodeOffset` / `nextEdgeOffset` until both `nodeHasMore` and `edgeHasMore` are false. Compare paged totals against intended counts.
- Confirm every edge source and target exists in the read-back nodes; confirm fields, edge enums and shape ids are accepted by the server rather than inferred.
- For a `shared` diagram, check that no internal-only notes, secrets or unannounced content appear in labels or notes.
- For archive/restore, verify `archivedAt` and that attempting edits is refused until restored.

## Failure handling

- **`approval_required` / `pending`:** do not claim success. Tell the person the exact action, `proposalId` and what to approve in Handoff; do not resubmit with a new nonce while the same action is pending.
- **`throttled`:** wait `retryAfterMs` (or tell the user the advised wait) and retry the identical call with the same nonce only if the retry is still the same logical action.
- **`stale`:** re-read with `get_diagram`; inspect what the human changed; re-plan and retry with a new nonce and the fresh `expectedUpdatedAt`.
- **Validation refusal (unknown shape, tone, icon, edge enum, handle, dangling edge, duplicate id, old node removal):** read the server message, call the relevant catalog/shape/template read, fix the argument, and retry with a corrected call. Do not blindly strip validation-relevant data.
- **Not found / forbidden / archived:** an internal diagram is hidden from clients and behaves as not found; archived diagrams must be restored before editing; archive/restore requires owner/admin. Report the boundary instead of working around it.
- **Unsupported capability (delete, export, import):** state it is unavailable in the MCP tool surface and offer the supported alternative (edit, archive, share `shared` visibility or describe the diagram).
- **Partial failure:** report which reads/writes returned `executed`, which remain pending or failed, and resume from the first incomplete item with fresh reads.

## Common mistakes

| Bad | Good |
|---|---|
| "I exported the diagram as PNG" when no export tool exists | "Handoff has no image export; the diagram lives in the project library with `shared` visibility." |
| Calls `create_diagram` with shape `"database"` guessed from memory | Calls `list_diagram_shapes`, uses the returned shape id (e.g. `cylinder` or `entity` as appropriate) |
| Calls `get_diagram` once and assumes the 25-node graph is complete | Follows `page.nodeHasMore` and reads the next page before editing |
| Calls `edit_diagram` with no `expectedUpdatedAt` after a human edited the canvas | Passes the `updatedAt` from the latest `get_diagram` and handles `stale` with a fresh read |
| Says "created" after a `pending` response | Reports the pending approval and stops |
| Uses `set_diagram_graph` to tweak one label and drops unmentioned nodes | Uses `edit_diagram.updateNodes` for the label |
| Sets `shared` by default | Keeps `internal` unless the user asked for client visibility and content is client-safe |

## Files in this skill

- [references/guide.md](references/guide.md) — routing table, lifecycle matrix, capability boundaries and failure playbook.
- [templates/record.md](templates/record.md) — diagram task record to fill before and after writes.
- [examples/example.md](examples/example.md) — worked request from preflight through creation and validation.
- [evals/evals.json](evals/evals.json) — six observable evaluation scenarios.
