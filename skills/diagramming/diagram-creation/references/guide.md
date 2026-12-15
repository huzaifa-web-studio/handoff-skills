# Diagram Creation — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Verified graph model

- **Node:** `id` 1–80; optional `x`,`y`; optional `width`/`height` 24–4000; optional `data` map. Data commonly includes `shape`, `label`, `tone`, `icon`, `text`, `fields`.
- **Tones:** neutral, info, success, warning, danger, teal, purple, lime.
- **Edge:** `id`, `source`, `target`, optional `sourceHandle`/`targetHandle` (`top`,`right`,`bottom`,`left`); `data` may include `label`, `cardinality`, `style` (`solid`,`dashed`,`dotted`), `routing` (`curved`,`step`,`straight`), `marker` (`arrow`,`triangle`,`diamond`,`crow`,`none`).
- **Kinds:** blank, flowchart, erd, use_case, class, state, sequence, architecture, mindmap, wireframe. Kind presets include templates; shapes are not restricted by kind.
- **Discovery:** use `get_diagram_template(kind)` for canonical field/participant/wireframe examples and `list_diagram_shapes` for authoritative ids and defaults. Custom data keys are preserved, but renderers only use keys they understand.

## Creation choices

| Situation | Call |
|---|---|
| Standard starting point, will customize later | `useTemplate: true` |
| Full known graph | pass `nodes` and `edges`, optional `autoLayout` |
| Build progressively with collaboration | empty canvas, then `edit_diagram` |

`create_diagram` runs under planning mode; it can require confirmation. Result is complete only when executed. After creation, use `get_diagram` to capture `updatedAt` for subsequent edits and verify the graph.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
