---
name: diagram-creation
description: >-
  Creates Ultra Handoff diagrams from a discovered catalog: get_diagram_catalog, list_diagram_shapes, get_diagram_template then create_diagram with a complete graph, starter template or empty canvas and optional dagre layout. Use when adding a new architecture, flow, ERD, sequence, state, use-case, class, mindmap or wireframe diagram.
---

# Diagram Creation

Diagrams are editable node/edge graphs, not pictures. Discover shape ids, data fields and edge options from the catalog before creating a graph.

## When to use

- A project needs a new editable diagram.
- A text description should become a first graph version in Handoff.

**Do not use for:** Editing an existing graph (use diagram-editing), diagram theory (diagram-types) or image export (no MCP tool exists).

## Scope and non-negotiable rules

- Call get_diagram_catalog before authoring; call list_diagram_shapes and get_diagram_template for the chosen kind when using non-basic data.
- Never invent shape ids, icon keys, tone names or edge enums. Use real shape ids such as pill, round, diamond, entity, class, state, participant, service, gateway, cylinder, queue, wf-box.
- A kind is a preset, not a restriction; any shape can be used in any kind.
- Use visibility internal by default; shared diagrams are client visible.
- No PNG/SVG/PDF export or external import exists.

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

1. Project id, diagram purpose and intended audience.
2. Entities/steps and their relationships, plus labels/cardinality that matter.
3. Existing diagrams from list_diagrams to avoid duplicates.
4. Whether a starter template is useful or a full graph is clearer.

## Workflow

1. get_agent_context; confirm write.
2. get_diagram_catalog; list_diagram_shapes filtered by group/search for every needed shape.
3. If helpful, get_diagram_template with kind to see a canonical graph; do not copy irrelevant content.
4. Design node ids, labels, fields and edge semantics. Keep node data minimal and consistent.
5. list_diagrams to check for an existing diagram that should be edited instead.
6. create_diagram with nodes and edges, or useTemplate true, or an empty canvas for incremental build. Use autoLayout when coordinates do not carry meaning.
7. If executed, get_diagram and verify counts, node ids, edges and updatedAt. If pending/approval_required, stop and report.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_diagram_catalog` | Kinds, groups, tones, icons, field formats, edge options, limits and workflow. |
| `list_diagram_shapes` | Renderer shape ids, labels, groups and default data. |
| `create_diagram` | projectId,title,kind?,visibility?,useTemplate?,nodes?,edges?,meta?,autoLayout?,clientNonce. |
| `get_diagram` | Read back metadata and paged graph; use returned updatedAt later. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Prefer 7–15 nodes for an overview; split detailed maps into linked diagrams.
- Name nodes after domain concepts, not coordinates. Use stable ids like api, db, client.
- Add fields for entity/class shapes using the catalog field shape; labels alone are not schemas.
- Set edge cardinality and labels for ERD/sequence semantics; do not rely on visual position.
- Use autoLayout direction LR for flows and TB for layered architecture when unsure.

## Validation

1. get_diagram totals and returned nodes/edges match the intended graph.
2. Every node shape and tone is from the catalog; every edge refers to existing node ids.
3. No duplicate existing diagram was created unnecessarily.
4. Visibility matches audience.

## Failure handling

- approval_required/pending — report awaiting approval; do not describe diagram as created.
- throttled — wait retryAfterMs and retry identical request with the same nonce.
- validation rejected enum/shape — re-read catalog/shapes and fix; do not guess again.

## Common mistakes

| Bad | Good |
|---|---|
| Skipping catalog and guessing shape ids | Discover real ids and use only those. |
| Making a picture-like wall of 40 nodes | Create an overview and split detail. |
| Claiming a diagram can be exported to PNG | Handoff MCP authors graphs only; say export is unavailable. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
