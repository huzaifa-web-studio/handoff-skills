---
name: documentation-maintenance
description: >-
  Safely maintains existing Ultra Handoff documents over time: reads current content, preserves human edits, merges changes and updates with expectedUpdatedAt. Use when revising, extending, correcting or refreshing an existing document rather than writing a new one.
---

# Documentation Maintenance

update_document replaces the entire markdown body. Maintenance is therefore a read–compare–merge–replace loop, not a patch API.

## When to use

- An existing doc is stale, incomplete, contradicted by later work or needs a section added.
- A document update conflicted because someone else edited it.

**Do not use for:** Creating a brand-new doc (use documentation-master) or auditing content quality only (documentation-review).

## Scope and non-negotiable rules

- Always call get_document immediately before updating and keep its updatedAt.
- Preserve every unaffected section, link, table row and identifier from the current body.
- Never silently remove human-authored content; call out deletions and get confirmation when material.
- Pass expectedUpdatedAt on update_document. On conflict, re-read and merge again.
- No delete exists; retiring a doc means updating content/title/link plan, not deleting.

## Inputs to establish

1. Document id, reason for change and authoritative new facts.
2. Current body and updatedAt from get_document.
3. Whether visibility should change; a visibility change affects clients.
4. Related milestones whose links may need adjustment.

## Workflow

1. get_agent_context; confirm write.
2. get_document and record updatedAt.
3. Locate the smallest section(s) to change and draft a merged full body.
4. If changing visibility, review whole content for client safety first.
5. update_document with title/markdown/visibility as needed, expectedUpdatedAt and a fresh nonce.
6. On executed, get_document again and diff mentally against the old body. Report what changed and any unresolved conflicts.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_document` | Reads body, metadata and updatedAt. |
| `update_document` | Whole-body replacement; expectedUpdatedAt guards race; markdown max 64,000. |
| `get_milestone` / `link_document` | Use when changed doc role affects milestone links. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Change only what the request and evidence justify. Rewrite for clarity only when asked or when the section is already being changed.
- Prefer append a dated update section over rewriting history when readers rely on old wording.
- If the doc grew past a readable size, propose splitting and linking; do not duplicate content silently.
- Treat status labels as evidence-based, not optimistic.

## Validation

1. Read-back equals intended merge and retains all unaffected sections.
2. updatedAt is newer and visibility is unchanged unless requested.
3. Report lists material removals or unresolved questions explicitly.

## Failure handling

- stale conflict — preserve current remote content and merge again; do not retry with stale timestamp.
- approval pending — report draft state, keep nonce for identical retry only.
- document not found — list documents; do not recreate without confirming intent.

## Common mistakes

| Bad | Good |
|---|---|
| Sending a regenerated whole doc from memory | Starts from get_document body and edits only relevant sections. |
| Retrying stale update with the same timestamp | Re-reads and merges. |
| Flipping visibility while editing text | Separates content and access changes. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
