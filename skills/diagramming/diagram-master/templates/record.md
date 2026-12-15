# Diagram task record

Use this record for any diagram request that involves a write, lifecycle change or review. Replace bracketed text; keep ids opaque exactly as returned by tools.

## Request and route

- User request: [one sentence]
- Action type: [create / edit graph / metadata / layout / archive / restore / read-only answer / capability refusal]
- Companion skill(s) loaded: [diagram-creation, diagram-editing, diagram-types, diagramming-best-practices, or none]
- Advisory or action: [advisory only / write requested]

## Preflight

- `get_agent_context` needed? [yes/no]; scopes: [read, write, approve]; approval mode noted: [yes/no]
- Project: `projectId` = `prj_...`, name = [name]
- Existing diagram search: `list_diagrams` query = [search/filters]; matches = [ids/titles]
- Target diagram: `diagramId` = `dgm_...` (or `new`), title = [title], kind = [kind], visibility = [internal/shared], archivedAt = [null/timestamp]
- Viewer capabilities: `canWrite` = [ ], `canArchive` = [ ], `canSeeInternal` = [ ]
- Source content read: [documents/milestones/direct user brief]; gaps/assumptions: [list]

## Runtime catalog evidence

- `get_diagram_catalog` called: [yes/no]; tones/icons/edge enums/layout directions confirmed: [yes/no]
- `list_diagram_shapes` calls: [group/search filters] → verified shape ids: [ids]
- `get_diagram_template(kind)` called for: [kind] → canonical usage noted: [fields, participants, markers, etc.]

## Graph plan

- Audience and sensitivity: [internal staff / client-visible shared]; secret check: [none present]
- Nodes (planned): [id — shape — label — tone — fields/notes]
- Edges (planned): [id — source → target — label — style/routing/marker/handle]
- Layout plan: [autoLayout direction + spacing / explicit positions; sequence or wireframe rationale]
- Create strategy: [useTemplate / complete graph on create / empty then edit]
- Replace strategy: [not applicable / full graph with all kept ids listed]

## Writes executed

| Step | Tool | clientNonce | expectedUpdatedAt | Result status | proposalId | Summary/data |
|---|---|---|---|---|---|---|
| 1 | [tool] | [nonce] | [timestamp or —] | [executed/pending/stale/failed] | [id] | [summary, counts] |

- Pending approvals: [proposalId + action, or none]
- Failed/stale steps and recovery: [details or none]

## Validation read-back

- `get_diagram` calls / pages read: [offsets; nodeHasMore/edgeHasMore final states]
- Metadata confirmed: title [ ], kind [ ], visibility [ ], archivedAt [ ], updatedAt [ ]
- Counts: expected [n nodes / e edges], read back [n / e]
- Changed elements verified: [node/edge ids and observed fields]
- Layout/positions verified: [direction/positions or subset nodes]
- Client-safety check (if shared): [labels/notes contain no secrets or unannounced internal detail]

## Report to user

- Outcome: [what exists now / what was refused]
- Pending or external: [approvals, owner/admin steps, web-app-only export]
- Unsupported requests stated: [delete/export/import/etc or none]
- Suggested next step: [link to companion skill or follow-up]
