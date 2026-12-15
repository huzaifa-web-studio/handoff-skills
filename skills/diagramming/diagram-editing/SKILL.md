---
name: diagram-editing
description: >-
  Edits existing Ultra Handoff diagrams safely: reads paged graphs, applies atomic edit_diagram batches, updates metadata, replaces graphs when necessary, auto-layouts and archives/restores. Use when changing nodes, edges, labels, layout, title, kind or visibility of an existing diagram.
---

# Diagram Editing

Graph writes are concurrent and can be destructive. Read with get_diagram, preserve current ids, and send minimal atomic edits with expectedUpdatedAt.

## When to use

- A diagram needs nodes/edges added, removed, relabelled or re-arranged.
- A large diagram must be inspected before modification or restored from archive.

**Do not use for:** Creating a new diagram from scratch (diagram-creation) or diagram type selection.

## Scope and non-negotiable rules

- Use get_diagram to inspect current graph; large graphs are paged with nodeHasMore/edgeHasMore and next offsets.
- Prefer edit_diagram over set_diagram_graph. set_diagram_graph removes every node/edge omitted from the replacement.
- Node data merges by default; use dataMode replace only when intended, and unsetDataKeys to remove a key.
- Removing a node also removes its edges.
- Pass expectedUpdatedAt on updates, graph changes and layout. On stale, re-read and reconcile.
- archive_diagram and restore_diagram require owner/admin; archive does not delete.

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

1. Project and diagram ids, current updatedAt.
2. The change requested and which nodes/edges it affects.
3. Any concurrent editors or pending work that might change the graph.

## Workflow

1. get_diagram with sufficient limits, then page until all relevant nodes and edges are loaded.
2. Plan exact operations: addNodes, updateNodes, removeNodeIds, addEdges, updateEdges, removeEdgeIds.
3. When adding an edge to a new node, use a stable new id and ensure both endpoints are known or added in the same call.
4. Call edit_diagram with expectedUpdatedAt and fresh nonce.
5. If executed, read back with get_diagram and verify affected nodes, edges, counts and updatedAt.
6. For layout-only work use layout_diagram with optional subset and direction. For metadata use update_diagram.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_diagram` | Paged read; filters nodeIds/edgeIds; returns updatedAt and totals. |
| `edit_diagram` | Atomic batch: add/update/remove nodes/edges, data merge/replace, optional autoLayout. |
| `update_diagram` | Title, kind, visibility only; graph untouched. |
| `layout_diagram` | Dagre layout, direction, spacing, optional node subset. |
| `archive_diagram` / `restore_diagram` | Reversible library membership change; owner/admin only. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Do not rename node ids casually; edges refer to ids. Keep labels user-facing and ids stable.
- For label-only change, updateNodes data `{label:"..."}`; data merges, so other keys survive.
- When replacing data, include all required fields such as shape or rendering breaks.
- If set_diagram_graph is unavoidable, build it from a full fresh read, not partial pages.

## Validation

1. Read-back shows exactly intended changes and no unintended edge loss.
2. Counts match expected deltas.
3. No stale overwrite; updatedAt is the new version.
4. Archive/restore state matches request and role allowed it.

## Failure handling

- stale conflict — re-read latest graph, reapply intended delta, new nonce and timestamp.
- node/edge not found — re-read ids; do not guess.
- partial edit rejected atomically — fix and resend; do not assume some operations applied.
- pending approval — report waiting; do not retry with new nonce.

## Common mistakes

| Bad | Good |
|---|---|
| Calling set_diagram_graph for one label change | Use edit_diagram updateNodes. |
| Editing from a partial page | Load full graph or target subset before destructive changes. |
| Forgetting removed nodes delete incident edges | State that impact in the change report. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
