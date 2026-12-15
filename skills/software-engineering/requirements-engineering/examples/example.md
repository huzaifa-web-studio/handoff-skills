# Example — Requirements for a Client Portal Intake

## User request

> "We need a client portal where clients sign in and see their project milestones. Write the requirements for Milestone 1: sign in and see a list of projects. Save it in Handoff and add acceptance criteria. Clients should see the requirements doc, and assume email/password login unless I say otherwise."

## Preflight reads

1. `get_agent_context` → person `usr_sam`, scopes include `read`, `write`, `approve`; planning mode auto for documents/milestones.
2. `list_projects { "search": "portal" }` → `prj_portal` "Client Portal".
3. `list_documents { "projectId": "prj_portal", "search": "brief" }` → `doc_brief` (kind `requirement`, shared). `get_document { "projectId": "prj_portal", "documentId": "doc_brief" }` → clients sign in, see their projects, no billing in phase 1; no auth method specified.
4. `list_milestones { "projectId": "prj_portal" }` → none yet.
5. `list_milestone_facets { "projectId": "prj_portal" }` → `{ "phaseNumbers": [], "versions": [], "tags": [] }`.
6. `suggest_assignees { "projectId": "prj_portal", "skills": ["backend", "auth"], "text": "Client portal authentication and project list" }` → top `usr_lee` for backend/auth.

## Step 1 — Create the shared requirement document

```json
{
  "projectId": "prj_portal",
  "title": "Requirements — Client portal phase 1 (sign in and project list)",
  "kind": "requirement",
  "visibility": "shared",
  "clientNonce": "req-portal-doc-01",
  "markdown": "# Requirements — Client portal phase 1\n\nStatus: proposed\nSource: brief `doc_brief` + user request on 2026-12-15.\n\n## Goal and users\nClients can sign in and see the projects they are working on with us. Staff see the same portal.\n\n## Functional requirements\n| ID | Requirement | Source | Priority |\n|---|---|---|---|\n| FR-1 | Client can sign in with email and password | user (assumed confirmation) | must |\n| FR-2 | After sign-in, client sees only projects they are a member of | brief | must |\n| FR-3 | Each project card shows name, status and next milestone due date | brief | must |\n| FR-4 | Client can sign out | inferred | must |\n\n## Non-functional requirements\n| ID | Requirement | Metric | Verification | Status |\n|---|---|---|---|---|\n| NFR-1 | Sign-in response time | p95 < 1.5 s on staging | load/timing check | proposed, not run |\n| NFR-2 | Session security | Session cookie HttpOnly, Secure, SameSite=Lax | security checklist | proposed, not run |\n\n## Constraints\n- CON-1: Existing project memberships from the delivery app are the source of truth for access.\n- CON-2: Billing is out of scope until phase 2.\n\n## Out of scope\n- OOS-1: Client editing project details.\n- OOS-2: Password reset self-service (manual admin reset acceptable for phase 1 — open question).\n- OOS-3: Billing/invoices.\n\n## Assumptions\n- ASM-1: Email/password authentication is acceptable for phase 1 (user stated to assume unless changed).\n- ASM-2: One workspace per client account; no multi-workspace switcher.\n\n## Open questions\n- OQ-1: Is self-service password reset required in phase 1? Blocks auth milestone scope.\n- OQ-2: Should clients see milestones only, or also documents/updates? Blocks FR-2 scope.\n"
}
```

Expected result: `status: "executed"`, `documentId: "doc_req_portal"`.

## Step 2 — Create the outcome-sized milestone with tracked criteria

Shown to user first: one milestone, "Clients sign in and see their projects", assigned to `usr_lee` (from suggestion), phase 1.

```json
{
  "projectId": "prj_portal",
  "title": "Clients can sign in and see their projects",
  "phaseNumber": 1,
  "status": "todo",
  "assigneeUserIds": ["usr_lee"],
  "clientNonce": "req-portal-mil-01",
  "description": "## Context\nFirst usable portal slice: a client signs in with email/password and lands on a list of their own projects. Billing is out of scope.\n\n## Acceptance criteria\n- [ ] Given valid credentials, a client signs in and reaches the project list\n- [ ] Given invalid credentials, sign-in shows a generic error and does not reveal whether the email exists\n- [ ] A client sees only projects where they are a member, verified with two test accounts\n- [ ] Each project card shows the project name, status and next milestone due date\n- [ ] Client can sign out and the session no longer loads the project list\n\n## Technical notes\n- Auth approach: email/password (ASM-1), session cookie flags per NFR-2.\n- Env keys needed: `$DATABASE_URL`, `$SESSION_SECRET` (declare only; values set by admin).\n- Out of scope: password reset unless OQ-1 confirms, billing.\n\n## Dependencies\n- Requires: decision on OQ-1 and OQ-2 before declaring this milestone ready.\n- Blocks: phase 2 billing milestone."
}
```

Expected: `executed`, `milestoneId: "mil_portal_auth"`.

## Step 3 — Link the shared requirements document as primary

```json
{
  "projectId": "prj_portal",
  "documentId": "doc_req_portal",
  "milestoneId": "mil_portal_auth",
  "isPrimary": true,
  "clientNonce": "req-portal-link-01"
}
```

Expected: `executed`. The doc is shared and primary for the milestone's requirements.

## Step 4 — One comment with open questions

```json
{
  "projectId": "prj_portal",
  "milestoneId": "mil_portal_auth",
  "markdown": "Requirements for phase 1 saved in **Requirements — Client portal phase 1** (`doc_req_portal`, shared, linked as primary).\n\nTwo answers needed before this milestone is ready:\n1. OQ-1: Is self-service password reset required in phase 1?\n2. OQ-2: Should clients see documents/updates too, or projects and milestones only?\n\nNo requirements are approved and no criteria are ticked yet.",
  "clientNonce": "req-portal-comment-01"
}
```

## Validation reads

- `get_document { "projectId": "prj_portal", "documentId": "doc_req_portal" }` → markdown intact, `visibility: "shared"`, linked to `mil_portal_auth`.
- `get_milestone { "projectId": "prj_portal", "milestoneId": "mil_portal_auth" }` → description contains 5 checklist items with ids; capture `updatedAt` for later edits; `locked: false`.
- `list_milestones { "projectId": "prj_portal" }` → one milestone, `phase: 1`, assignee `usr_lee`.

## Failure branch

Suppose the user then asks to add "self-service password reset with email verification" to this milestone and it is already locked after review. Do not edit the locked description. Call `create_change_request`:

```json
{
  "projectId": "prj_portal",
  "milestoneId": "mil_portal_auth",
  "title": "Add self-service password reset to phase 1 sign-in",
  "markdown": "## What changed\nAdd self-service password reset with emailed verification link to phase 1.\n\n## Why\nClient asked during review; previously OOS-2.\n\n## Impact\n- Scope: adds reset token flow, email provider integration and two checklist criteria.\n- Time/cost: unknown; requires estimate review.\n- Risk: email deliverability dependency.\n\n## Proposed approach\nSeparate milestone after sign-in slice, or reopen mil_portal_auth if priority is confirmed.\n\n## If declined\nPassword reset stays out of phase 1 as originally agreed; admin manual reset remains the workaround.",
  "clientNonce": "req-portal-cr-01"
}
```

If `update_milestone` instead returns stale `expectedUpdatedAt` on a non-locked milestone, re-read with `get_milestone`, merge the human's edit, explain the conflict and retry with the new timestamp and a fresh nonce. If `create_change_request` returns `approval_required`, tell the user it is pending and do not claim it is open.
