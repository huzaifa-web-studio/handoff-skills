---
name: documentation-master
description: >-
  Routes documentation work in Ultra Handoff: chooses document shape and visibility, writes or updates via MCP, links documents to milestones and gets a review. Use for any request to create, organize, edit, review or publish project documentation.
---

# Documentation Master

Documents are durable project records stored as sanitized rich text. This skill is the router and quality gate for the documentation domain.

## When to use

- A request touches project documents as a whole rather than one syntax question.
- You need to choose between brief, spec, guide, reference, runbook or release notes, and decide visibility and links.

**Do not use for:** Diagram-only authoring, milestone planning without documents, or pure copy-editing outside Ultra Handoff.

## Scope and non-negotiable rules

- Read existing docs before creating a new one; extend or link rather than duplicate.
- Default visibility is internal. Shared documents are visible to clients and must be safe for that audience.
- Updates replace the full body; preserve untouched content and use expectedUpdatedAt.
- A document is not proof of implementation. Distinguish confirmed facts from proposals and unverified claims.
- Write only verified markdown syntax and never include secret values.

## Inputs to establish

1. Project id and audience/purpose of the requested writing.
2. Existing document inventory from list_documents and relevant content from get_document.
3. Whether the doc must be linked to a milestone and which kind/visibility fits.
4. Missing facts that change correctness; ask rather than invent.

## Workflow

1. Call get_agent_context to confirm access and write mode.
2. Call list_documents and search for overlaps; read the closest existing docs.
3. Choose the document shape and specialist skill from the table in references/guide.md.
4. Draft with the right outline, marking assumptions and unknowns.
5. Create with create_document or update with update_document using fresh nonce and expectedUpdatedAt.
6. Link to milestones with link_document when it belongs to delivery work.
7. Read back with get_document and, for shared docs, check client-safe visibility and content.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_documents` / `get_document` | Inventory and read first. |
| `create_document` / `update_document` | Create or replace body; update is whole-document and guarded by expectedUpdatedAt. |
| `link_document` / `unlink_document` | Relate docs to milestones; unlink keeps the document. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Load document-formatting for syntax questions, technical-documentation for the document shape, documentation-linking for relations, documentation-maintenance for safe edits and documentation-review for audits.
- Choose kind from purpose: requirement for briefs/specs, reference for guides/architecture/contracts, note for onboarding/notes, test for verification reports. kind is free text but consistency helps filtering.
- A request for a quick answer does not need a document unless the answer must persist.

## Validation

1. The document exists with the intended title, kind, visibility and body confirmed by get_document.
2. Every milestone relation requested is visible and primary flags are intentional.
3. No secret value is present and shared content has no internal-only details.

## Failure handling

- approval_required/pending — report awaiting approval, do not treat as saved.
- Stale update — re-read and merge; never overwrite newer human edits.
- Duplicate found — update or link the existing doc instead of creating another.

## Common mistakes

| Bad | Good |
|---|---|
| Creating a second architecture doc because search was skipped | Search and read first; update or link the canonical doc. |
| Marking every doc shared | Default internal; share only reviewed, client-safe content. |
| Claiming a doc was created while awaiting approval | Report the exact pending state. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
