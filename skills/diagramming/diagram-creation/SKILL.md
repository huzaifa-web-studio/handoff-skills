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
