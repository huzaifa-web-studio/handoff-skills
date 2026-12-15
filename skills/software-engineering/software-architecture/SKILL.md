---
name: software-architecture
description: >-
  Turn a product brief or technical problem into an Ultra Handoff architecture
  record: an overview document, a component or sequence diagram, measurable
  non-functional requirements, explicit assumptions and ADR-style decisions.
  Use when someone asks to design a system architecture, choose components or
  technology, draw an architecture diagram, document non-functional constraints
  or record an architecture decision in Handoff.
---

# Software Architecture

Architecture work in Ultra Handoff produces records a client and an engineer can both read: what the system is, why it is shaped this way, what it must satisfy, and what remains unproven. A diagram or document never proves code exists, was scanned or was deployed.

## When to use / do not use

Use when:
- A project needs an architecture overview, component boundaries, data flow or trust boundaries.
- A technical decision needs options, trade-offs and consequences recorded for later readers.
- Non-functional requirements (performance, availability, security, cost, portability) need measurable targets.
- Someone asks for an architecture or sequence diagram in Handoff.

Do not use:
- To capture feature requirements and acceptance criteria: use `requirements-engineering`.
- To specify request/response contracts: use `api-design`; for schemas and migrations use `database-design`.
- To threat-model or audit security: use `security-review`.
- To run a build, inspect a repository or deploy: Ultra Handoff MCP has no such tools.

## Scope and non-negotiable rules

- Architecture content is a **proposal and decision record**, not evidence that implementation exists. Label every component as `existing`, `planned` or `assumed`; say `not verified` when you have not read code or infrastructure outside MCP.
- MCP tools do not read repositories, inspect cloud resources, run load tests, scan code or deploy. When a coding/tool environment is available outside MCP, verify there and cite the file, command or output; otherwise ask or mark unverified.
- Never put secret values, private keys, tokens or connection strings with credentials in a document, diagram, comment or attachment. Write env chip references such as `$DATABASE_URL` and declare key names with `create_environment_variable` (no value).
- Do not invent constraints, traffic numbers, SLAs or client approvals. Record them under Assumptions or Open questions.
- Shared documents and diagrams are client-visible. Keep internal cost models, security weaknesses and staff-only trade-offs `internal` unless explicitly safe to share.
- No delete tool exists. Correct records with `update_document` (full-body replace), `edit_diagram`, comments or new versions; pass `expectedUpdatedAt`.
- A write counts only when the result reports `executed`; `approval_required` / `pending` need the person to approve, and `throttled` needs retry after `retryAfterMs`.

## Inputs to establish

Read before proposing architecture:
1. `get_agent_context` — scopes (`read`, `write`, `attach`, `approve`), approval mode, budget.
2. `list_projects` / `get_project` — find the project, its delivery URLs and capabilities.
3. Existing brief, requirements, decisions and diagrams: `list_documents`, `get_document`, `list_diagrams`, `get_diagram`.
4. Existing plan: `list_milestones`, `get_milestone`, and `list_milestone_facets` when proposing phases/versions.
5. Constraints you must ask about if absent: expected scale/users, deployment target, data sensitivity, budget ceiling, team skills, hard deadlines or preferred stack. Ask only what changes the design; otherwise write explicit assumptions.

## Workflow

1. **Preflight.** Call `get_agent_context`. If write scope is missing, produce a draft in chat and say it cannot be saved. Read the project and existing architecture/requirement docs and diagrams.
2. **Frame the problem.** In 5–8 lines state users, core use cases, quality attributes that dominate the design, constraints and the decisions that must be made. Separate facts from assumptions.
3. **Choose the smallest useful views.** Typical set: one `architecture` context/container diagram, one `sequence` diagram for the riskiest flow, and optionally an `erd` owned by database work. Do not diagram what a table explains better.
4. **Discover diagram capabilities at runtime.** Call `get_diagram_catalog`, then `list_diagram_shapes` (filter by group or search) or `get_diagram_template` for the chosen kind. Shape ids, tones, icons and edge enums are runtime values; never guess them.
5. **Create or edit the diagram.** Use `create_diagram` with `kind: "architecture"` (or `"sequence"`), explicit `nodes`/`edges`, `visibility: "internal"` unless client-facing, `autoLayout: true`, and one `clientNonce`. For later changes call `get_diagram`, then `edit_diagram` with `expectedUpdatedAt`; use `layout_diagram` only when positions should be rearranged.
6. **Write the architecture document.** `create_document` with `kind: "reference"` (or `"note"`), a title ≤200 chars and markdown ≤64,000 chars: context, components, data flow, quality attributes table with measurable targets and verification method, decisions, risks, assumptions, open questions. Mark planned items. Set `visibility: "shared"` only for client-appropriate content.
7. **Record decisions where they will be read.** A consequential decision belongs in the document as an ADR block (Context / Options / Decision / Consequences / Status). If the decision concerns one milestone, also post one concise `create_comment` on that milestone.
8. **Declare required configuration names.** If the design depends on env vars, `list_environments` / `list_environment_keys`, then `create_environment_variable` with `key`, `note` (purpose and where to obtain it) and `restricted: true` for sensitive values. Never ask for or write a value.
9. **Link and scope.** `link_document` to the relevant milestone (`isPrimary: true` only when it is that milestone's primary shared requirement/spec) and, if implementation work does not exist, propose milestones with `create_milestone` only after showing the plan to the user. Put measurable acceptance criteria as `- [ ]` lines inside the milestone `description`; only descriptions track checklists.
10. **Read back.** Validate with `get_document`, `get_diagram` (paginate with `nodeOffset`/`edgeOffset` if needed) and `list_documents` / `list_diagrams`.

## Tool rules

- `create_document` requires `projectId`, `title`, `markdown`, `clientNonce`; `kind` max 32 chars, `visibility` defaults to `internal`.
- `update_document` replaces the whole `markdown`. Read with `get_document`, merge your edit, then send `expectedUpdatedAt`.
- `create_diagram` accepts up to 600 nodes and 1200 edges; node `data` carries `shape`, `label`, `tone`, `icon`; edge `data` carries `label`, `cardinality`, `style`, `routing`, `marker`. Call catalog/template first.
- `edit_diagram` applies atomically; `set_diagram_graph` removes any node/edge not in the new arrays, so prefer `edit_diagram` for small changes.
- `update_milestone.description` replaces the entire body and any checklist items in it. Preserve existing `- [ ]` lines and item ordering or ids can change.
- Use one unique `clientNonce` (8–64 chars of `A-Za-z0-9_-`) per logical action; reuse only for an identical retry.
- Never claim an approval, architecture sign-off or deployment from writing a document.

## Decision rules

- **Diagram vs prose:** use a diagram for topology, major runtime flow or state; keep prose for rationale, constraints and tables. One readable diagram beats five incomplete ones.
- **Shared vs internal:** share the target architecture and public constraints; keep internal vulnerabilities, vendor pricing and unresolved political trade-offs internal.
- **Document kind:** `reference` for durable architecture overviews/ADRs; `note` for working discovery notes; `requirement` for testable NFRs owned with requirements work.
- **Milestone granularity:** architecture does not become one milestone per component. Propose a walking-skeleton or contract milestone and group later components by user-visible outcome.
- **New information vs drift:** if design changes agreed scope, raise `create_change_request` instead of silently editing locked scope; check `get_milestone` lock state.
- **Unverifiable claims:** phrase as "planned: ...", "assumed: ...", "not verified: ...". Never state "load-tested", "deployed" or "reviewed" unless evidence was observed.

## Validation

- `get_document` returns the full body, kind, visibility and linked milestones; confirm the stored title, markdown and visibility.
- `get_diagram` returns nodes/edges and `updatedAt`; confirm node count, labels and that every edge references an existing node.
- `list_documents` / `list_diagrams` confirm visibility and links.
- Confirm no secret values appear in any written content (only `$KEY` or placeholder strings).
- Report what was verified inside Handoff and what remains unverified outside it.

## Failure handling

- `approval_required` / `pending`: stop that write, tell the user exactly which document/diagram awaits approval, and do not describe it as created.
- `throttled` with `retryAfterMs`: wait and retry once with the same `clientNonce` for an identical request; do not fan out parallel writes.
- Stale `expectedUpdatedAt`: re-read with `get_document` / `get_diagram`, merge human edits, explain the conflict, then retry with the new timestamp and a new nonce.
- Invalid shape/icon/enum: re-run `get_diagram_catalog` / `list_diagram_shapes`; never invent shape ids.
- Milestone locked: do not force description edits; record decisions as comments or raise a change request.
- Missing scopes or forbidden resource: report the exact restriction returned by the tool and stop; do not look for another tool to bypass it.

## Common mistakes

- Bad: "Created the architecture and verified the system handles 10k RPS." Good: "Documented target 500 concurrent bookings (assumed, unverified) and a load-test acceptance item in milestone M."
- Bad: pasting `postgres://user:pass@host/db` into design notes. Good: "Uses `$DATABASE_URL`; key declared on Production environment, value set by admin."
- Bad: rewriting the whole document from memory and overwriting a colleague's edits. Good: read, merge, pass `expectedUpdatedAt`.
- Bad: guessing node `shape: "api"` and having create fail. Good: read the catalog/template, use a returned shape id.
- Bad: marking NFR acceptance items done without evidence. Good: leave checklist unticked and label them "planned verification".

## Files in this skill

- [references/guide.md](references/guide.md) — diagram authoring rules, NFR checklist, ADR schema and edge cases.
- [templates/record.md](templates/record.md) — architecture overview + ADR record template.
- [examples/example.md](examples/example.md) — worked booking-platform architecture with exact tool calls.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios for this skill.
