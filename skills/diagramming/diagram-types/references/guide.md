# Diagram Types — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Concept → supported modeling

| Concept | Preset | Shapes / data guidance | Limit |
|---|---|---|---|
| System architecture | architecture | service, gateway, database/cylinder, queue, cache, storage, external | Not an infrastructure inventory with costs |
| Database schema | erd | entity/entity-view shapes with fields `{name,type,key}`; relationship edges with cardinality | No physical DDL generation |
| Business flow | flowchart | pill/round, diamond decisions, labelled edges | No executable workflow |
| API interaction | sequence | participant and message edges; check template for ordering semantics | No dedicated timing engine documented |
| User journey | flowchart or architecture | stages/actions as nodes, touchpoints as labelled edges/notes | No dedicated journey preset |
| Data flow | flowchart or architecture | processes, cylinder/storage stores, external nodes, labelled flows | Security boundaries are visual conventions only |
| Deployment | architecture | regions as containers/frames, services, gateways, queues, datastores | Not linked to real cloud resources |
| State machine | state | state, state-initial, state-final, fork/transitions | No code generation |
| Class/domain model | class | class/interface/enum + fields per template | Not full UML metamodel promise |
| Use case | use_case | actor, ellipse use cases, frame boundary, associations | Not executable |
| Mind map | mindmap | central node and branches | Not a task hierarchy |
| Wireframe | wireframe | wf-frame, wf-mobile, wf-box, wf-image, wf-button primitives | Low fidelity only |

Always verify exact shape ids and accepted data via the runtime catalog and template. Custom data keys may be stored but only documented keys are rendered.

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
