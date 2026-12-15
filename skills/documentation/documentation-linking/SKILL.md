---
name: documentation-linking
description: >-
  Connects Ultra Handoff documents to milestones and manages primary requirement links with link_document and unlink_document. Use when deciding which documents a milestone needs, linking/unlinking existing docs or resolving missing/multiple primary requirements.
---

# Documentation Linking

Document links connect project knowledge to delivery work. A link does not copy content and does not make a milestone depend on another. Unlinking preserves the document. Only `isPrimary` changes which shared requirement the milestone treats as primary.

## When to use

- A milestone must reference its requirement, spec, test report or guide.
- Links are wrong, duplicated or absent; a requirement doc must become primary.

**Do not use for:** Creating document content (use documentation-master) or treating links as a task dependency graph.

## Scope and non-negotiable rules

- Inspect actual links with get_milestone and document metadata with get_document before changing them.
- isPrimary is for a shared requirement document, not a test report or internal note.
- One primary requirement per milestone is the safe convention unless the project owner confirms otherwise.
- unlink_document removes only the relation; never imply the document is deleted.
- Visibility still gates access: internal docs are refused to clients even when linked.

## Inputs to establish

1. Project and milestone ids.
2. Existing document ids and their titles, kinds, visibility and links.
3. Which document should be primary and why.

## Workflow

1. get_agent_context; confirm write.
2. get_milestone to see current linked documents and scope.
3. list_documents/get_document to verify candidate docs and their visibility.
4. Decide link set: primary requirement, supporting reference/test report.
5. Call link_document or unlink_document with clientNonce.
6. Read get_milestone again and verify the relation.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `link_document` | projectId, documentId, milestoneId, optional isPrimary, clientNonce. |
| `unlink_document` | projectId, documentId, milestoneId, clientNonce; no content loss. |
| `get_milestone` | Source for current links and to confirm final state. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Link the brief/spec/contract that defines the outcome as primary requirement; link setup guides, designs and test reports as supporting.
- If the target doc is internal and the milestone is client-facing, warn that clients cannot read it.
- Prefer linking an existing canonical doc over creating a duplicate.
- Do not unlink the only requirement until a replacement is linked and verified.

## Validation

1. get_milestone shows exactly the intended links after each change.
2. At most one primary requirement unless an explicit exception was recorded.
3. No document content changed during link operations.

## Failure handling

- permission denied — check project role and scope; do not try another write tool.
- stale/missing ids — re-read project docs and milestone; ids are opaque.
- partial failure — report each successful relation and retry only failed ones.

## Common mistakes

| Bad | Good |
|---|---|
| Unlinking a doc to "remove" it | Explain unlink only; doc remains and can be relinked. |
| Linking every doc as primary | One primary requirement; supporting docs non-primary. |
| Assuming a link grants client access | Check doc visibility. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
