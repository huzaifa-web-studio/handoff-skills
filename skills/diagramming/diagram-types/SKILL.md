---
name: diagram-types
description: >-
  Chooses and models appropriate Ultra Handoff diagram kinds for architecture, ERD, flowcharts, sequence, state, class, use case, mindmap, wireframe, user journey and data flow. Use when deciding what to draw and mapping the concept onto the ten supported kinds and catalog shapes.
---

# Diagram Types

Handoff has ten kind presets: blank, flowchart, erd, use_case, class, state, sequence, architecture, mindmap, wireframe. A preset is a starting template; any registered shape can be used in any kind. Journeys, data flow and deployment are modeled using supported shapes rather than separate preset APIs.

## When to use

- You know the idea but need to select the right diagram or translate a non-preset diagram (journey, data flow, deployment) into supported shapes.
- A diagram kind seems unsupported or a model does not fit a preset.

**Do not use for:** Graph editing mechanics (diagram-editing) or general color/layout advice (diagramming-best-practices).

## Scope and non-negotiable rules

- Call get_diagram_catalog and get_diagram_template for the chosen kind before authoring; list_diagram_shapes for exact ids and data semantics.
- Base modeling on the question the reader must answer, not on visual novelty.
- A preset does not enforce notation: ERD cardinality and sequence order must be encoded in node/edge data that the renderer supports.
- Do not claim a dedicated journey/data-flow/deployment preset or exporter; model them with supported shapes and say which preset you used.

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

1. The core question: structure, flow, ownership, state, interaction order, schema, UX or deployment.
2. Audience and required level of detail.
3. Known entities, actors, steps, states, fields, protocols or environments.

## Workflow

1. State the question in one sentence.
2. Choose from the mapping table in references/guide.md; read catalog and template.
3. List nodes and relationships in plain language, marking what is conceptual versus physical.
4. Map to catalog shapes and edge data. Verify the model answers the question without unlabeled arrows.
5. Create with diagram-creation or modify with diagram-editing.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_diagram_catalog` / `get_diagram_template` | Authoritative kinds and canonical data for ERD fields, class members, state symbols, sequence participants and wireframes. |
| `list_diagram_shapes` | Find renderer ids; never guess. |
| `create_diagram` | Choose kind for template/start and put true semantics in node/edge data. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Architecture: components, sync/async connections, trust/data boundaries, deployment nodes if relevant.
- ERD: entities with fields/keys and cardinality labels.
- Flowchart: actions and labelled branches; diamonds are decisions.
- Sequence: participants across the top, ordered messages; order matters, not just edges.
- User journey: flowchart/architecture-style stages with user actions, touchpoints and pain points as notes.
- Data flow: processes, stores (cylinder/storage), external entities and labelled flows.
- Deployment: architecture/mindmap-style regions, services, gateways, queues and data stores.

## Validation

1. Every arrow is labelled or self-evident from standard notation.
2. The diagram matches the selected question and audience.
3. Shapes and data fields exist in the catalog.

## Failure handling

- No preset fits — use blank or closest kind and state the convention.
- Feature unsupported (timeline/swimlane advanced semantics) — use supported shapes without implying richer behavior.
- Export requested — explain not available.

## Common mistakes

| Bad | Good |
|---|---|
| Drawing a deployment diagram and calling it a new kind | Use architecture preset and supported shapes. |
| Using ERD with labels only and no cardinality | Add edge cardinality and fields where the template supports them. |
| Using sequence preset without ordering semantics | Model participants/messages per template and note ordering. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
