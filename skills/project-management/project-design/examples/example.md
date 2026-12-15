# Example: design and set up a booking site project

## User request

> Set up a Handoff project for my barber shop booking site. It is one shop; customers pick a slot and book, and the owner needs to see the day. Nothing is built yet. We will start with the booking flow only, then add reminders later. The project will be called "Fade & Blade Booking" with slug `fade-blade-booking`.

## Preflight reads

Call `get_agent_context`:

```json
{}
```

Expected result (illustrative shape):

```json
{
  "status": "executed",
  "person": { "id": "usr_2c91ad", "name": "Huzaifa" },
  "workspace": { "slug": "hws" },
  "scopes": ["read", "write", "attach", "approve"],
  "approvalModes": { "project": "approval", "planning": "auto", "content": "approval" },
  "usage": { "writeBlocked": false },
  "catalog": { "avatarKinds": ["image", "icon", "emoji"], "avatarIcons": ["calendar", "scissors", "rocket", "code"] }
}
```

Call `list_projects` with `search`:

```json
{ "search": "Fade & Blade" }
```

Expected result: `{ "items": [], "hasMore": false }`. No existing project, so create one.

## Design decisions (shown before writing)

- Outcome: a visitor can pick an available slot and submit a booking; the owner can see that day's bookings.
- First release: public service page, booking submit, owner day view. Later: email reminders, deposits (explicitly out of scope for now).
- Visibility: brief is client-visible (`shared`).
- Phase strategy: phase 1 = booking flow; phase 2 = reminders later. Version label: none yet. These are milestone fields later, not created here.
- Assumptions: single shop, single timezone, no online payment in phase 1.
- Open question: who supplies reminder email copy? Default: shop owner supplies before phase 2.

## Create the project

Call `create_project`:

```json
{
  "name": "Fade & Blade Booking",
  "slug": "fade-blade-booking",
  "description": "Single-shop booking site: customers pick a slot and book; the owner sees the day's bookings.",
  "avatarKind": "icon",
  "avatarIcon": "calendar",
  "clientNonce": "pd_fade_project_01"
}
```

Expected result:

```json
{
  "status": "executed",
  "projectId": "prj_7b41d0",
  "name": "Fade & Blade Booking",
  "slug": "fade-blade-booking"
}
```

No delivery URLs were supplied, so none are sent. If the user later gives real URLs, call `update_project` with `projectId`, only the changed URL fields, and a new `clientNonce`.

## Write the brief

Call `create_document`:

```json
{
  "projectId": "prj_7b41d0",
  "title": "Project brief: Fade & Blade Booking",
  "kind": "requirement",
  "visibility": "shared",
  "markdown": "# Project brief: Fade & Blade Booking\n\n## Goal\nCustomers can see services and book an available slot online; the owner sees the day's bookings.\n\n## Definition of done\nThe public page lists services; a customer can submit a booking for an open slot; the owner can sign in and see the day's bookings. The client accepts the first release.\n\n## Who uses it\nCustomers booking a slot; the shop owner managing the day. The shop owner accepts the work.\n\n## Must have\n- Public services page\n- Slot selection and booking submission\n- Owner day view of bookings\n\n## Later\n- Email confirmation and reminders\n\n## Constraints\nSingle shop, one timezone. No existing system supplied; hosting and stack not yet chosen.\n\n## Non-functional\n- Not yet defined — owner: shop owner to confirm before build\n\n## Integrations\n- None confirmed for phase 1\n\n## Out of scope\n- Online deposits or payments\n- Multiple shops or staff logins\n- Customer accounts\n\n## Assumptions\n- One shop and one timezone\n- Bookings are visible to the owner without a customer account\n\n## Open questions\n- Reminder email provider and copy — default: owner supplies before phase 2\n- Hosting and domain — owner to confirm before release\n\n## Risks\n| Risk | Likelihood | Impact | Mitigation | Trigger | Owner |\n| --- | --- | --- | --- | --- | --- |\n| Content/services list arrives late | Medium | Medium | Use agreed draft services; swap copy before acceptance | Services missing at phase 1 review | Shop owner |\n",
  "clientNonce": "pd_fade_brief_01"
}
```

Expected result:

```json
{
  "status": "executed",
  "documentId": "doc_brief_01",
  "title": "Project brief: Fade & Blade Booking",
  "visibility": "shared"
}
```

## Validation reads

Call `get_project`:

```json
{ "projectId": "prj_7b41d0" }
```

Call `list_documents`:

```json
{ "projectId": "prj_7b41d0", "search": "brief" }
```

Call `get_document`:

```json
{ "projectId": "prj_7b41d0", "documentId": "doc_brief_01" }
```

Confirm the returned title, visibility `shared`, markdown body, and `updatedAt` (for example `2026-12-15T10:02:11.000Z`). Report project id, document id, assumptions/open questions, and that milestones are not yet created.

## Failure branch

If `create_project` returns:

```json
{ "status": "approval_required", "message": "Confirm project creation in Handoff" }
```

Then:

1. Tell the user the project is awaiting confirmation in Handoff or the client.
2. Do **not** create the brief or claim `prj_7b41d0` exists.
3. After approval, retry the identical `create_project` call with the same `clientNonce` (`pd_fade_project_01`) so it cannot duplicate. Only use the `projectId` returned once the status is `executed`.

If a later deliverable fails with `throttled`, read `retryAfterMs` and wait before retrying that same call with the same `clientNonce`.
