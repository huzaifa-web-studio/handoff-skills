---
name: diagramming-best-practices
description: >-
  Designs readable, maintainable Ultra Handoff diagrams: clear purpose, 7–15 node overviews, semantic naming, labelled edges, restrained tones, consistent direction, accessible labels and stable ids. Use when planning or reviewing diagram quality and layout.
---

# Diagramming Best Practices

A diagram is useful when a reader answers the intended question in seconds and an editor can change it without breaking references. Treat layout and naming as part of the model.

## When to use

- You are about to create or substantially revise a diagram.
- A diagram is crowded, ambiguous, inconsistently coloured or hard to maintain.

**Do not use for:** Catalog mechanics or editing syntax alone (diagram-creation/editing), or choosing the diagram type.

## Scope and non-negotiable rules

- One primary question per diagram. Split overview from detail.
- Use labels that are meaningful without the legend; avoid unexplained abbreviations.
- Colour conveys status/type only when a key or obvious convention exists; never rely on colour alone.
- Use stable domain ids; change labels freely, avoid changing ids.
- Keep client-visible diagrams free of internal hostnames, credentials or sensitive topology.

## Inputs to establish

1. Audience and the decision/understanding the diagram supports.
2. The entities and relationships that must be visible at this zoom level.
3. Whether the diagram will be shared with clients.

## Workflow

1. Write the diagram question and intended takeaway.
2. Choose type; list nodes and edges; remove anything not needed for the question.
3. Assign shapes/tones by semantic category and verify catalog values.
4. Group related components spatially; choose one dominant flow direction.
5. Label edges with verbs/cardinality where direction alone is ambiguous.
6. Render/read back via get_diagram; check totals, clutter, crossed flows and missing labels.
7. Ask a reviewer to explain the diagram back; revise anything they misread.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_diagram` | Read the persisted graph after layout or edit for review. |
| `layout_diagram` | Dagre spacing and direction; optional subset avoids disrupting pinned areas. |
| `edit_diagram` | Rename labels or adjust positions without replacing the graph. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Overview: about 7–15 nodes; detail diagrams can be larger when paged and focused.
- Consistent tone semantics: one meaning per tone in a diagram.
- Prefer short verb labels on edges, nouns on nodes; add units to numbers.
- Direction: LR for process flows, TB for hierarchies/layers. Use layout only where positions carry no meaning.
- Notes for caveats; do not hide critical assumptions only in colour.

## Validation

1. A reader can state the takeaway from the diagram alone.
2. Every edge has clear direction/semantics and every non-obvious abbreviation is defined.
3. No node/edge is orphaned or visually overlaps.
4. Client-shared diagram contains no sensitive internal detail.

## Failure handling

- Too large to read — split into overview and detail diagrams.
- Layout overlaps labels — increase spacing or relayout subset; do not manually fine-tune before trying clean layout.
- Stale diagram — compare with source docs and update through diagram-editing.

## Common mistakes

| Bad | Good |
|---|---|
| Decorative colours and icons without meaning | Reserve tone for one consistent category/status. |
| Unlabelled arrows in a complex flow | Label with action and outcome/cardinality. |
| Changing ids to make labels nicer | Keep ids stable and update label data. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
