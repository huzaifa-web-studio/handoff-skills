---
name: project-design
description: >-
  Design a new or existing Ultra Handoff project before delivery is planned: define the outcome, users, scope boundaries, constraints, non-functional requirements, integrations, risks and artifact strategy, then create or update the Handoff project, its identity and delivery links, and write the project brief or design document. Use when someone says "design this project", "set up a project in Handoff", "write the project brief", "define scope and requirements", "create the project", or "choose project details, links and phases". Not for scheduling milestones, assigning work, or running delivery.
---

# Project Design

Turn a request into a well-shaped Handoff project and an agreed brief. The output is one honest project record plus the smallest set of documents a reader will actually reopen.

## When to use / do not use

Use when:

- A new client or internal project must be set up in Ultra Handoff/Handoff.
- An existing project's description, identity, links or scope need to be defined or corrected.
- Someone asks for a project brief, requirements baseline, constraints, non-functional targets, integrations, risks, or phase/version strategy at the project level.

Do not use when:

- The project already exists and the task is to break it into milestones: use `project-planning` and state that milestones are the unit of work.
- The task is only to report progress or update one milestone: use `project-status-reporting` or `milestone-management`.
- You are asked to delete a project or manage workspace members: there is no delete tool and no member-administration tool.

## Scope and non-negotiable rules

- **Tools only:** `get_agent_context`, `list_projects`, `get_project`, `search`, `create_project`, `update_project`, `archive_project`, `unarchive_project`, `list_documents`, `get_document`, `create_document`, `update_document`, `upload_attachment`, `create_comment`, `list_milestone_facets`, `list_milestones`.
- **No delete.** `archive_project` makes a project read-only and removes it from the active list; `unarchive_project` restores it. Use archive/restore only on explicit request.
- **No invented facts.** Never invent URLs, client names, deadlines, budgets, team capability, availability, identities or commitments. If the user did not supply a delivery URL, omit it.
- **No secrets.** Write `$KEY` only as an environment-key reference in content, never a value. Do not ask the user to paste secrets into chat.
- **Identity:** use `avatarKind` plus `avatarIcon` from `get_agent_context.catalog.avatarIcons`, or `avatarEmoji`, or `avatarColor`, or a `logo` uploaded with `upload_attachment` using `surface: "project"`.
- **Writes are complete only on `executed`.** `approval_required` or `pending` is not success. Each write needs a unique `clientNonce` (8–64 chars, `[A-Za-z0-9_-]`).
- **Client visibility:** `shared` documents are client-visible; `internal` is staff only. Choose deliberately and never move sensitive content to `shared` without instruction.
- MCP does not edit code, deploy, manage members, or create repositories. Those are external work.

## Inputs to establish

Read before asking:

1. `get_agent_context` — granted scopes, approval mode, usage/budget, avatar catalog.
2. `list_projects` (with `search` when the user named the project) and `get_project` — reuse an existing project; check links, members, role and capabilities.
3. `list_documents` / `get_document` — see whether a brief or spec already exists, and its `updatedAt`.

Ask at most five grouped questions only for what changes the design:

- What outcome makes this successful, and who accepts it?
- Who uses it, and what must the first release include versus leave for later?
- What existing systems, stacks, hosting, data or integrations must it fit?
- What constraints and non-functional targets apply (deadline, compliance, performance, accessibility, browser/device support)?
- What is explicitly out of scope, and should the brief be client-visible (`shared`) or staff-only (`internal`)?

If information is missing but safe to assume, write the assumption in the brief with a correction path. Do not stall a small job for questions that do not change the design.

## Workflow

1. **Preflight.** Call `get_agent_context`, then `list_projects`. If a matching project exists, call `get_project` and treat this as an update. If the connection is read-only or writes are blocked, stop after producing the design and say what cannot be written.
2. **Expand the request.** Fill the design frame in `templates/record.md`: outcome, users/acceptor, must-have, later, constraints, non-functional requirements, integrations, risks, out of scope, assumptions, open questions, phase/version strategy.
3. **Scale artifacts.**
   - Small/focused job: one project brief document (`kind: "requirement"`).
   - Medium/large job: brief plus a short spec/design note (`kind: "requirement"` or `"note"`), with risks and integration notes in a table. Avoid creating documents nobody will reopen.
4. **Create or update the project.**
   - New: `create_project` with `name`, unique lowercase `slug`, `description` (≤300 chars), identity if known, real delivery links only, and `clientNonce`. Capture returned `projectId`.
   - Existing: `update_project` for only the fields that change; send full `clientNonce`. Do not overwrite fields you did not read.
   - Links must be absolute `http`/`https` URLs. `logo` must come from `upload_attachment` with `surface: "project"`.
5. **Create or update the brief/spec.** Use `create_document` with `projectId`, `title`, `markdown` (≤64,000 chars), `kind`, `visibility` (defaults to `internal`), `clientNonce`. If updating, call `get_document` first and pass `expectedUpdatedAt` and the full replacement `markdown`.
6. **Define phase and version strategy only at a high level.** Do not create milestones or phases here. State intended numeric phases (`phaseNumber` 1–999 later) and version labels (string ≤64 later) in the design so `project-planning` can apply them. Phases and versions are labels/fields on milestones, not separate entities.
7. **Record open questions and risks.** Put them in the brief or spec with owner/trigger/default. Do not create commitments silently.
8. **Validate.** Re-read with `get_project`, `list_documents`, and `get_document`; confirm identity, links, visibility and content.
9. **Report.** Summarize project id, document ids, decisions, assumptions and open questions. Hand off to `project-planning` when milestones are requested.

## Tool rules

- `create_project`: required `name` (1–200), `slug` (1–80, lowercase URL segment), `clientNonce`; optional `description` (≤300), identity, and absolute URLs for `repositoryUrl`, `developmentUrl`, `stagingUrl`, `productionUrl`. Slug must be workspace-unique.
- `update_project`: partial fields; `logo: ""` clears the logo; `avatarIcon`, `avatarEmoji`, `avatarColor` accept `null` to clear. Archive/restore use separate tools. All require `clientNonce`.
- `create_document`: required `projectId`, `title` (≤200), `markdown` (≤64,000), `clientNonce`; `kind` is free text ≤32 (common: `requirement`, `note`, `reference`, `test`); `visibility` `internal` or `shared`; optional `milestoneId` (omit in design unless linking a specific milestone).
- `update_document`: pass `documentId` and `expectedUpdatedAt` from `get_document`; `markdown` replaces the entire body, never a partial patch.
- `archive_project` / `unarchive_project`: explicit user request only. Archived project becomes read-only and leaves the active list.
- `upload_attachment`: no `clientNonce`; `filename`, `contentType`, `dataBase64`, `surface: "project"`. Pending uploads need `complete_upload`.
- Read results may be truncated near 8,000 characters; page lists (`page`/`pageSize`) rather than assuming completeness.

## Decision rules

- **New vs existing:** Reuse an existing project (same slug/name/owner) by default; do not create duplicates. If a similar project exists but scope differs, ask before creating.
- **Visibility:** Default brief to `shared` when a client will read or accept it; `internal` for internal-only work. Specs with operational detail may stay `internal`. Never leak staff notes or credentials.
- **Brief length:** Keep the brief under one page. Every line should let a reviewer decide scope or acceptance.
- **Out of scope:** Always make this specific; it prevents later scope disputes.
- **Non-functional requirements:** Record only concrete, checkable targets; if unknown, state "not yet defined" with an owner and don't invent numbers.
- **Integrations:** Name the service, purpose, failure behaviour, and the environment key names if known. Do not claim an integration is configured just because a key name is listed.
- **Risks:** Give each a likelihood, impact, mitigation, trigger and owner.
- **Archive:** Never archive as a substitute for "delete" unless the user asks to archive. Explain no deletion exists.

## Validation

- `get_project(projectId)` returns the name, slug, description, identity, links and caller capabilities matching what you intended.
- `list_documents(projectId)` shows the new/updated document with expected title, kind and visibility.
- `get_document(projectId, documentId)` returns the body you wrote and the updated `updatedAt`.
- If the project is shared-facing, check no internal-only notes, secrets, or unapproved commitments appear in `shared` content.

## Failure handling

- **`approval_required` / `pending`:** the write is not done. Tell the user it needs approval in Handoff or the client; retry the same call with the same `clientNonce` only after approval. Do not reference a project/document id that was not returned as executed.
- **`stale`:** re-read the project/document, reconcile the newer human edit, then retry with fresh `expectedUpdatedAt` and a new `clientNonce` for the new action.
- **`throttled`:** wait at least `retryAfterMs`; follow `hint`; do not spam.
- **Slug conflict / validation error:** read the error, choose a corrected slug or field, explain the change; do not silently create a second project with a different name.
- **Partial failure:** report exactly what exists (e.g. project created, document failed approval), then resume from the missing item after fresh reads.
- **Not found / no access:** report that the project is unavailable and ask for the correct project or access; do not fabricate an id.

## Common mistakes

- **Bad:** Creating a project for every phrase the user mentions. **Good:** Search `list_projects` first; reuse or update the existing project.
- **Bad:** Inventing a production URL or emoji identity not provided. **Good:** Omit unknown links; use a catalog icon or leave identity default.
- **Bad:** Putting checkboxes (`- [ ]`) in the brief. **Good:** Use bullets/tables in documents; `- [ ]` checklist lines belong only in milestone descriptions.
- **Bad:** Creating ten design documents for a one-week job. **Good:** Write one brief; add a spec only when a decision inside it would otherwise be guessed.
- **Bad:** Treating phases/versions as records to create. **Good:** Document the numbering/label scheme; actual `phaseNumber`/`version` fields live on milestones later.
- **Bad:** Calling `archive_project` when asked to delete. **Good:** Explain deletion is unavailable and offer archive only if reversible hiding is acceptable.

## Files in this skill

- [references/guide.md](references/guide.md) — detailed schemas, discovery questions, artifact sizing, edge cases.
- [templates/record.md](templates/record.md) — project design record and brief template.
- [examples/example.md](examples/example.md) — worked design and setup scenario with exact tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
