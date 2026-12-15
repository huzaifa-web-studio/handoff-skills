---
name: project-documentation-workflow
description: >-
  Runs end-to-end project documentation work in Ultra Handoff: inventory existing docs, plan coverage and audience, author with specialists, link to milestones, add useful diagrams, review and publish safely. Use when building or refreshing a documentation set, not for one syntax fix.
---

# Project Documentation Workflow

Compose documentation-master, technical-documentation, document-formatting, documentation-linking, documentation-maintenance, documentation-review and diagram skills only when each step needs them. MCP stores documents; it does not render exports or delete docs.

## When to use

- A project needs a coherent docs set or a handover/release documentation pass.
- Docs are scattered, overlapping or risky to share.

**Do not use for:** Writing a single trivial doc, or editing syntax without planning (use domain specialists).

## Scope and non-negotiable rules

- Inventory before authoring; prefer updating/relinking existing canonical docs over duplicates.
- Default internal; shared docs are client visible and need review.
- All writes may be approval-gated; no claim until executed. Preserve content on updates with expectedUpdatedAt.
- No delete; retiring docs is a documented convention via title/status/link cleanup or owner-managed app action.
- No document comments/folders/export tools; don’t promise them.

## Inputs to establish

1. Project/feature, audience(s), purpose, timeline and existing docs.
2. Facts/requirements and diagrams needed; access to source knowledge.

## Workflow

1. get_agent_context; get_project; list_documents (page through) and read relevant existing docs.
2. Build a coverage matrix: doc shape/audience/visibility/kind/linked milestones; identify duplicates/gaps/stale docs.
3. Plan with user: which docs create/update, audience, owners, review order. Load technical-documentation and diagram-types as needed.
4. Author/update one doc at a time using verified markdown; upload attachments only when they add value and allowed.
5. Link docs to milestones with link_document; designate primary shared requirements deliberately.
6. Review with documentation-review rubric; fix blockers; verify shared visibility sanitized.
7. Read back all final docs and report created/updated/pending/unverified items.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `list_documents` / `get_document` | Inventory and full reads. |
| `create_document` / `update_document` | Authoring; no delete. |
| `link_document` / `unlink_document` | Milestone relationships. |
| `get_diagram_catalog` / `create_diagram` | Diagrams only after discovery. |
| `upload_attachment` | Allowed files only within size/type limits. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Not every project needs every doc shape. Small project: brief + setup/reference. Medium/release: add architecture/spec/test/runbook.
- Shared docs: keep secret-free and client-relevant; internal risks stay internal.
- Diagrams are separate objects; embed references in docs only if using a real supported URL format — otherwise name the diagram title and id.
- Documentation review before marking shared when content risk exists.

## Validation

1. Coverage matrix complete against request; each doc has owner/audience/status.
2. All created/updated docs verified via get_document and links via get_milestone.
3. No secret values, no duplicate canonical docs.
4. Pending approvals and unverified external claims separated.

## Failure handling

- approval pending — list each, do not create again.
- stale update — re-read/merge.
- upload pending — complete before embed or mark missing.
- read denied — record gap.

## Common mistakes

| Bad | Good |
|---|---|
| Authoring 10 docs before showing plan | Inventory and agree scope first. |
| Defaulting everything shared | Internal unless reviewed client-safe. |
| Skipping read-back | Verify every write. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
