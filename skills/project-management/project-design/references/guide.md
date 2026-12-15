# Project design guide

## What "design" covers

Project design is the pre-planning layer. It answers what exists at the end, for whom, under what constraints, and what will not be built. It produces:

1. A Handoff project record (created or updated).
2. A brief document (and optionally a spec/design note).
3. A small set of explicit assumptions, open questions and risks.
4. A phase/version strategy stated in words, not created as objects.

Milestone breakdown, scope entries, checklists, dependencies and assignments belong to `project-planning`. Phases and versions are fields on milestones, never standalone entities.

## Preflight

Call `get_agent_context` once. It returns the acting person, workspace, granted scopes, approval mode per tool group, daily budget/usage, and `catalog.avatarIcons` (and avatar kinds). A write needs `write`; uploads need `attach`; formal decisions need `approve`. If `usage.writeBlocked` is true, plan and write the design into chat only.

Then call `list_projects` (optionally `search`) to avoid duplicates. When a candidate exists, call `get_project` and `list_documents`. A project may already have a brief; update it rather than creating a second one.

## Discovery frame

Ask only questions whose answers change the design. A good maximum is five grouped questions.

| Area | Must establish | If missing |
| --- | --- | --- |
| Outcome | What exists at the end that does not exist now | Ask; this drives everything |
| Users and acceptor | Who uses it and who signs off | Ask or record assumption |
| Scope | Must-have first release vs later | Ask; separate must/later |
| Existing context | Stack, systems, data, integrations | Ask; flag as risk if unknown |
| Constraints | Deadline, compliance, hosting, budget shape, brand | Record what is given; never invent a date or number |
| Non-functional | Performance, accessibility, browser/device, security, retention | Use "not yet defined" with owner if unknown |
| Visibility | Client should read the brief? | Default to `shared` if client work, else `internal` |

Do not ask about implementation trivia that a planner can decide later. Do not ask for secrets. Never guess member availability, team skills or rates; those are not part of project design.

## Project fields (exact)

`create_project` requires:

- `name`: 1–200 chars.
- `slug`: 1–80 chars, lowercase URL segment, workspace-unique.
- `clientNonce`: 8–64 chars from `[A-Za-z0-9_-]`; unique per logical action.

Optional:

- `description`: ≤300 chars. Write one or two concrete sentences, not marketing.
- Identity: `avatarKind` (`image`, `icon`, `emoji`, defaults to image) with one of:
  - `avatarIcon`: curated key from `catalog.avatarIcons` in `get_agent_context`;
  - `avatarEmoji`: one emoji;
  - `avatarColor`: six-digit hex such as `#11643d`;
  - `logo`: URL from `upload_attachment` with `surface: "project"` (images only, PNG/JPEG up to 5 MB).
- Delivery links: `repositoryUrl`, `developmentUrl`, `stagingUrl`, `productionUrl`; absolute `http` or `https` URLs up to 2,000 chars. Record only links the user supplied or that are verified elsewhere. Never guess a URL.

`update_project` takes the same fields partially plus required `projectId` and `clientNonce`. To clear on update: `logo: ""`; `avatarIcon`, `avatarEmoji`, `avatarColor` accept `null`. Archiving and restoring use `archive_project` / `unarchive_project` (both need `clientNonce`), are confirmation-gated, and are not deletion.

## Brief template rules

Create with `create_document`:

- `projectId`, `title` (≤200), `markdown` (≤64,000), `clientNonce` required.
- `kind`: free text ≤32; use `requirement` for an agreed brief/spec, `note` for working design notes.
- `visibility`: `internal` (default) or `shared` (client-visible). Shared content is client-visible when executed.
- `milestoneId` optional; omit for a project-level brief.

Keep these sections, in order: Goal, Definition of done, Who uses it, Must have, Later, Constraints, Non-functional, Integrations, Out of scope, Assumptions, Open questions, Risks (optional table).

Rules of thumb:

- One page is enough for most projects; a medium product may add a separate spec (`kind: "requirement"` or `"note"`).
- No `- [ ]` checkboxes in documents. Handoff only tracks checklist lines in milestone descriptions.
- Every assumption is something a person could correct. Every open question has a default or an owner.
- Every risk has an owner and an observable trigger.
- Out of scope must name things a reader might otherwise assume are included.
- Use `$KEY` for environment key references; never write a secret value.

## Artifact scaling

| Project shape | Artifacts in design | Notes |
| --- | --- | --- |
| One flow / small job | Project + one brief | Don't create a spec nobody opens |
| Small product | Brief + short spec note | Data model/auth if non-obvious |
| Medium product | Brief + spec (`requirement`/`note`) | Include integrations, non-functional, risks |
| Large / multi-release | Brief + spec for first release | Name later releases only; don't plan all phases in detail |

Any document you create must be one someone will reopen. Otherwise keep the paragraph in the brief.

## Phase and version strategy (words only)

- Phase: numeric label `phaseNumber` on milestones, integer 1–999 at creation. No phase entity, no phase goal/status/dates. If a phase needs goals or exit criteria, the plan will write a project document.
- Version: string ≤64 on a milestone, e.g. `v1.0.0` or `v1`. No version entity or release object. Keep labels short (≤32 chars) for list filters.
- In design, state a simple scheme: how many phases for the first release, whether releases use versions, and which phase is demoable first. Actual field writes happen in planning.

## Updating an existing brief

1. `list_documents` (with `search` if helpful), then `get_document` to capture `updatedAt`.
2. Build the complete new markdown — `update_document.markdown` replaces the entire body.
3. Call `update_document` with `expectedUpdatedAt` and a fresh `clientNonce`.
4. Re-read to confirm.

If a person edited concurrently, the response is `stale`; re-read, reconcile, then retry. Do not overwrite silently.

## Edge cases

- **Duplicate name/slug:** list before creating; if a similar but distinct project exists, ask which to use.
- **Archived project:** it is read-only; restore with `unarchive_project` only if the user wants to edit it.
- **Deletion request:** no delete tool exists. Explain; offer archive or correcting the record.
- **Logo upload:** `upload_attachment` takes `filename`, `contentType`, `dataBase64`, `surface`. It is not idempotent and has no `clientNonce`. If status is pending, poll with `complete_upload` using `uploadId`; only use the returned URL.
- **Read-only connection:** produce the design and exact proposed calls; don't claim a project exists.
- **Members:** `get_project` shows members and caller capabilities, but there is no invite/remove/role tool. Ask a workspace owner/admin to change membership in the app.
- **No repository/deployment tools:** links are metadata only; MCP cannot create repos or deploy.

## Completion checklist

- [ ] Preflight reads done; duplicate checked.
- [ ] Project created or updated with real identity and links only.
- [ ] Brief/spec created or updated with correct visibility and exact field limits.
- [ ] Assumptions, out-of-scope and open questions recorded.
- [ ] Phase/version approach described, not created as fake entities.
- [ ] Read-back validated; result reported.
