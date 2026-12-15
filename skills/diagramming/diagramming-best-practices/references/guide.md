# Diagramming Best Practices — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Review checklist

1. **Purpose:** one sentence question; title matches it.
2. **Scope:** reader can identify boundary; external/out-of-scope items are marked.
3. **Notation:** shapes, cardinality, direction and labels carry meaning; legend or conventions are clear where needed.
4. **Density:** overview readable at fit-to-screen; detail split when needed.
5. **Consistency:** same concept has same name, shape and tone across the diagram.
6. **Accessibility:** text does not rely on colour alone; contrast stays readable with the chosen tones; no tiny label-only shapes for critical facts.
7. **Security:** shared diagram is client-safe.
8. **Maintainability:** stable ids, node data documented through the graph, layout reproducible via direction/spacing.

## Practical defaults

- Start with `layout_diagram` direction LR for flows and TB for layered systems.
- Typical spacing: node 40–80, rank 80–160, adjusted for label lengths. These are starting points, not schema limits.
- Use containers/frames for boundaries (for example VPC or client boundary) and a `note` for assumptions.
- Keep positions out of authored JSON until after a first auto-layout; then pin only if spatial meaning matters.

No image export exists, so readability within Handoff's canvas is the deliverable.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.

## Readable diagram contract

- Labels are names, not descriptions: node labels 1–4 words / ~32 chars; edge labels 1–3 words / ~24 chars; no newlines, code, URLs or paragraphs.
- Put technical detail in linked documents or entity/class fields, not in labels.
- Omit ordinary node `width`/`height`; expect roughly 160–260 × 56–96 px. Resize only containers/wireframes/participants where size has meaning.
- Do not use frame/container/swimlane as generic steps. Their defaults are large grouping surfaces.
- Keep overview diagrams to 5–12 nodes (max ~15); split instead of creating a dense wall.
- A read-back can verify data, not visual quality. Ask a person to inspect the rendered diagram when layout/appearance matters.
