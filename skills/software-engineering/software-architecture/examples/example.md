# Example — Architecture for a Barber Shop Booking Platform

## User request

> "Design the architecture for the barber shop booking site: customers pick a slot and book, the owner sees the day. We will use Next.js and a managed Postgres, and want online payments later via hosted checkout. Put the architecture and diagram in Handoff for the client."

## Preflight reads

1. `get_agent_context` → person `usr_ana`, workspace `ws_barber`, scopes `["read","write","attach","approve"]`, planning mode `auto` for documents/diagrams, budget remaining 42 actions.
2. `list_projects { "search": "barber" }` → `prj_barber` "Barber Shop Booking".
3. `get_project { "projectId": "prj_barber" }` → repositoryUrl set, members and capabilities confirm write.
4. `list_documents { "projectId": "prj_barber" }` → `doc_brief` (kind `requirement`, shared).
5. `get_document { "projectId": "prj_barber", "documentId": "doc_brief" }` → goal, single shop, customer + owner roles, no payments in MVP.
6. `list_milestones { "projectId": "prj_barber" }` → `mil_booking` "Customers can book and owner sees the day", status `todo`, updatedAt `2026-12-15T09:10:00.000Z`.
7. `get_diagram_catalog {}` and `list_diagram_shapes { "group": "architecture" }` → verifies shapes `service`, `gateway`, `cylinder`, `queue` and tones/icons.
8. `get_diagram_template { "kind": "architecture" }` → confirms node/edge structure used below.

## Step 1 — Create the architecture diagram

```json
{
  "projectId": "prj_barber",
  "title": "Barber booking — MVP architecture",
  "kind": "architecture",
  "visibility": "shared",
  "nodes": [
    { "id": "web", "data": { "shape": "service", "label": "Next.js app (customer + owner)", "tone": "info", "icon": "globe" } },
    { "id": "api", "data": { "shape": "service", "label": "Booking API (route handlers)", "tone": "success", "icon": "code" } },
    { "id": "db", "data": { "shape": "cylinder", "label": "Managed Postgres", "tone": "warning", "icon": "database" } },
    { "id": "email", "data": { "shape": "cloud", "label": "Email provider (planned)", "tone": "neutral" } }
  ],
  "edges": [
    { "id": "n1", "source": "web", "target": "api", "data": { "label": "HTTPS / JSON" } },
    { "id": "n2", "source": "api", "target": "db", "data": { "label": "SQL (pooled)" } },
    { "id": "n3", "source": "api", "target": "email", "data": { "label": "Confirmation email (planned)", "style": "dashed" } }
  ],
  "autoLayout": true,
  "clientNonce": "arch-diagram-mvp-01"
}
```

Expected result: `status: "executed"`, `diagramId: "dia_barber_arch"`. If the shape id `cloud` is not returned by your catalog read, choose a returned shape instead rather than guessing.

## Step 2 — Create the architecture document

```json
{
  "projectId": "prj_barber",
  "title": "Architecture overview — barber booking MVP",
  "kind": "reference",
  "visibility": "shared",
  "milestoneId": "mil_booking",
  "markdown": "# Architecture — barber booking MVP\n\nStatus: proposed\n\n## Context\nSingle shop, one barber chair, customers book a slot; owner views the day. Next.js frontend and managed Postgres are team choices (given). Online payments are out of MVP; hosted checkout is a later extension.\n\n## Components\n| Component | Responsibility | Status |\n|---|---|---|\n| Next.js app | Customer booking UI and owner day view | planned |\n| Booking API | Slot generation, validation, idempotent create | planned |\n| Managed Postgres | bookings, services, opening hours | planned |\n| Email provider | Booking confirmation | planned |\n\nDiagram: `dia_barber_arch` (shared).\n\n## Key flow\n1. Customer loads slots for a service and date.\n2. API filters open slots from opening hours minus existing bookings.\n3. Create booking runs in a transaction; a unique constraint on `(service_id, starts_at)` prevents double-booking on retry.\n4. Confirmation email is sent after commit (best-effort; retry queue later if needed).\n\n## Non-functional targets (proposed, none verified)\n| Attribute | Target | Verification | Status |\n|---|---|---|---|\n| Performance | p95 create booking < 800 ms at 50 concurrent users | load test in staging | not run |\n| Availability | 99.5% monthly, single region | monitoring | assumed |\n| Privacy | No card data stored in MVP | no payment collection in MVP | proposed |\n| Recovery | Daily managed backup, RPO 24h / RTO 4h | restore drill | not run |\n\n## ADR-001: Managed Postgres with exclusion/unique constraint for slots\n- Status: proposed\n- Options: (A) Postgres unique/range constraint; (B) application-level lock only; (C) external booking SaaS.\n- Decision: A — database constraint is the final guard against double booking; C rejected for data ownership; B kept as friendly UX check only.\n- Consequences: migrations required; constraint changes need care.\n\n## Configuration\n`$DATABASE_URL` and `$EMAIL_API_KEY` needed for staging/production (key names declared separately; values never stored here).\n\n## Assumptions\n- One shop, one timezone, no staff accounts beyond owner for MVP.\n- Payment checkout is deferred; no PCI scope in MVP.\n\n## Open questions\n- Is owner login password-based or magic-link?\n- Which email provider and sender domain?\n\n## Verification\n- Handoff records only; no repository or runtime checks were performed."
}
```

Call with `clientNonce: "arch-doc-mvp-01"`. Expected result: `status: "executed"`, `documentId: "doc_arch_mvp"`.

## Step 3 — Link document and declare config keys

```json
{
  "projectId": "prj_barber",
  "documentId": "doc_arch_mvp",
  "milestoneId": "mil_booking",
  "isPrimary": false,
  "clientNonce": "arch-link-01"
}
```

Then `list_environments { "projectId": "prj_barber" }` → `env_prod` "Production". `list_environment_keys { "projectId": "prj_barber", "environmentId": "env_prod" }` → no keys yet.

```json
{
  "projectId": "prj_barber",
  "environmentId": "env_prod",
  "key": "DATABASE_URL",
  "note": "Managed Postgres connection string; obtain from database provider dashboard and set in Handoff app.",
  "restricted": true,
  "clientNonce": "arch-env-db-01"
}
```

Expected: `executed`. The key appears as "Not set" until a person fills it.

## Step 4 — Decision comment on the milestone

```json
{
  "projectId": "prj_barber",
  "milestoneId": "mil_booking",
  "markdown": "Architecture proposal recorded in **Architecture overview — barber booking MVP** (`doc_arch_mvp`) with diagram `dia_barber_arch`.\n\nDecision needed from owner: ADR-001 database constraint guard, and owner login method (open question). Nothing is verified in code yet."
}
```

with `clientNonce: "arch-comment-01"`.

## Validation reads

- `get_document { "projectId": "prj_barber", "documentId": "doc_arch_mvp" }` → body matches, `visibility: "shared"`, linked to `mil_booking`.
- `get_diagram { "projectId": "prj_barber", "diagramId": "dia_barber_arch" }` → 4 nodes, 3 edges, `updatedAt` captured.
- `list_environment_keys { "projectId": "prj_barber", "environmentId": "env_prod" }` → `DATABASE_URL` present, restricted, `isSet: false` (name only).

## Failure branch

Suppose `create_diagram` returns `throttled: true, reason: "rate", retryAfterMs: 4000`. Do not create the document while pretending the diagram exists. Wait 4 seconds and retry the **same** payload with the **same** `clientNonce: "arch-diagram-mvp-01"`. If instead it returns `approval_required`, tell the user the diagram is awaiting approval and do not claim it exists; you may still draft the document text in chat, but wait to call `create_document` or clearly label the diagram link as pending until the approval returns `executed`.
