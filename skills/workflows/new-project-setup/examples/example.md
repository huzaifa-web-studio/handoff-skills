# Example — setting up a barber shop booking site

User request: "Set up a new Handoff project for my barber shop booking site. One shop, customers pick a slot and book, the owner sees the day's appointments. Nothing is built yet. I want it live in about three weeks. The client is me, so it can all be internal for now."

## 1. Preflight

```json
get_agent_context {}
```

Expected result shape (illustrative):

```json
{
  "person": { "id": "usr_owner", "name": "Owner" },
  "workspace": { "id": "ws_demo" },
  "scopes": ["read", "write", "attach", "approve"],
  "approvalMode": { "project-writes": "automatic", "planning": "approval_required" },
  "catalog": { "avatarIcons": ["scissors", "rocket", "code"] }
}
```

Check for existing project:

```json
list_projects { "search": "barber", "limit": 20 }
```

Result: `{ "items": [], "hasMore": false }`. No duplicate exists.

## 2. Discovery summary

Five questions were answered in the request or one follow-up: outcome = online booking; users = customers and shop owner; must-haves = slot picker, booking confirmation, owner day view; existing = nothing; acceptance = owner accepts. Assumptions: single timezone, no online payment in v1, client does not need shared docs yet.

## 3. Create project

```json
create_project {
  "name": "Barber Shop Booking",
  "slug": "barber-booking",
  "description": "Single-shop appointment booking site with customer slot picker and owner day view.",
  "avatarKind": "icon",
  "avatarIcon": "scissors",
  "clientNonce": "nps-create-project-01"
}
```

Expected result: `{ "status": "executed", "projectId": "prj_barber" }`. Only on `executed` continue with `prj_barber`.

## 4. Create the brief

```json
create_document {
  "projectId": "prj_barber",
  "title": "Project brief — Barber Shop Booking",
  "kind": "requirement",
  "visibility": "internal",
  "markdown": "# Barber Shop Booking\n\n## Goal\nLet customers book a haircut slot online and give the owner a daily view.\n\n## Users\nCustomers; shop owner.\n\n## Must-haves\n- Pick an available slot and book\n- Booking confirmation\n- Owner sees the day's appointments\n\n## Out of scope for v1\n- Online payments\n- Multiple shops\n\n## Constraints\n- Target: live in about three weeks\n\n## Assumptions\n- One timezone\n- Owner accepts the work\n\n## Open questions\n- Opening hours and slot length",
  "clientNonce": "nps-create-brief-01"
}
```

Expected result: `{ "status": "executed", "documentId": "doc_brief" }`.

## 5. Requirements and diagram (diagram discovery first)

Create requirements document:

```json
create_document {
  "projectId": "prj_barber",
  "title": "Requirements — booking v1",
  "kind": "requirement",
  "visibility": "internal",
  "markdown": "## User stories\n- As a customer I can see available slots and book one.\n- As the owner I can see the day's bookings.\n\n## Acceptance\n- A booked slot is no longer offered to other customers.\n- Owner day view lists bookings in time order.",
  "clientNonce": "nps-create-requirements-01"
}
```

Result: `{ "status": "executed", "documentId": "doc_reqs" }`.

Diagram preflight (required):

```json
get_diagram_catalog {}
list_diagram_shapes { "group": "architecture", "limit": 50 }
get_diagram_template { "kind": "architecture" }
```

Then create from the verified template rather than guessing shape ids:

```json
create_diagram {
  "projectId": "prj_barber",
  "title": "Booking v1 architecture",
  "kind": "architecture",
  "visibility": "internal",
  "useTemplate": true,
  "clientNonce": "nps-create-diagram-01"
}
```

Expected result: `{ "status": "executed", "diagramId": "dia_arch" }`. (Later edits would use `edit_diagram` with `expectedUpdatedAt` from `get_diagram`.)

## 6. Show plan, then create milestones

Proposed phases in chat: Phase 1 = bookable core; Phase 2 = owner view and launch.

```json
create_milestone {
  "projectId": "prj_barber",
  "title": "Walking skeleton: one bookable slot",
  "description": "## Outcome\nA customer can pick one seeded slot and receive a confirmation.\n\n## Acceptance criteria\n- [ ] Slot list renders from stored availability\n- [ ] Booking a slot persists and confirms to the customer\n- [ ] Booked slot is not offered again\n\n## Dependencies\n- None\n\n## Evidence\n- Manual booking of one slot plus storage read-back",
  "status": "todo",
  "phaseNumber": 1,
  "startDate": "2026-12-15",
  "dueDate": "2026-12-22",
  "clientNonce": "nps-create-mil-walking-01"
}
```

Result: `{ "status": "executed", "milestoneId": "mil_walk" }`.

The same pattern creates `"Owner day view"` (`phaseNumber: 1`, `mil_owner`, checklist: owner sees today's bookings; times are ordered; empty day shown) and `"Launch on production"` (`phaseNumber: 2`, `mil_launch`, checklist includes production URL smoke check and rollback step documented). Dates and phase numbers are illustrative values supplied by the owner.

Link the requirements document as primary requirement on the first milestone:

```json
link_document {
  "projectId": "prj_barber",
  "documentId": "doc_reqs",
  "milestoneId": "mil_walk",
  "isPrimary": true,
  "clientNonce": "nps-link-reqs-walk-01"
}
```

## 7. Declare environment and key names

```json
create_environment {
  "projectId": "prj_barber",
  "name": "Production",
  "description": "Live booking site",
  "position": 1,
  "clientNonce": "nps-create-env-prod-01"
}
```

Result: `{ "status": "executed", "environmentId": "env_prod" }`.

```json
create_environment_variable {
  "projectId": "prj_barber",
  "environmentId": "env_prod",
  "key": "DATABASE_URL",
  "note": "Postgres connection string for live bookings. Owner copies from the database provider dashboard into Handoff.",
  "restricted": true,
  "clientNonce": "nps-create-var-db-01"
}
```

Result: `{ "status": "executed" }` — row exists and shows "Not set". The agent never asks for or writes the value.

## 8. Verify by reading back

```json
list_milestones { "projectId": "prj_barber", "status": "all", "pageSize": 50 }
get_milestone { "projectId": "prj_barber", "milestoneId": "mil_walk" }
list_documents { "projectId": "prj_barber", "pageSize": 50 }
list_milestone_facets { "projectId": "prj_barber" }
list_environment_keys { "projectId": "prj_barber", "environmentId": "env_prod" }
list_diagrams { "projectId": "prj_barber" }
```

Expected reads confirm: 3 milestones with phases 1/1/2; `mil_walk` description checklist has item ids; docs are internal; facets show phaseNumbers `[1, 2]`; `DATABASE_URL` has `"set": false`; diagram `dia_arch` exists internal. Report: project `prj_barber`, first milestone `mil_walk`, unassigned (no assignee info provided), open question about opening hours, and the owner must set `DATABASE_URL` in Handoff.

## 9. Failure branch — pending approval on environment

Suppose `create_environment` responds:

```json
{ "status": "approval_required", "approvalId": "apr_123", "clientNonce": "nps-create-env-prod-01" }
```

Correct behaviour: do not call `create_environment_variable` with a guessed environment id and do not say the environment exists. Tell the owner: "Creating the Production environment is waiting for your approval in Handoff. Once approved, I will declare `DATABASE_URL` as Not set." When confirmed, re-read `list_environments` to get the new id, then create the variable with a fresh nonce.

If a call returns `{ "throttled": true, "reason": "rate", "retryAfterMs": 2500 }`, wait 2500 ms and retry the identical call with the same `clientNonce`; do not create a second milestone.
