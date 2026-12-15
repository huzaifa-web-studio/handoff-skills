---
name: document-formatting
description: >-
  Formats content for Ultra Handoff documents, milestone descriptions and comments using the verified markdown dialect that the server converts to sanitized rich text. Use for headings, lists, checklists, tables, code blocks, links, images, file attachments, mentions, environment chips and choosing the right block.
---

# Document Formatting

Handoff content write tools accept markdown up to 64,000 characters and convert it server-side into Plate nodes behind a sanitizer. Write the smallest verified dialect; unsupported syntax becomes plain text or is rejected.

## When to use

- You need to write or repair markdown that Handoff will store as rich content.
- A block type may not be supported or may need specific syntax.
- You need to embed a verified user mention, environment key, image or file.

**Do not use for:** Diagram graph authoring, prose quality review or general software documentation strategy.

## Scope and non-negotiable rules

- Use supported markdown only; never send raw Plate JSON or HTML.
- Documents allow headings `#` through `####`; deeper headings clamp to level 4. Comments use a narrower heading profile where headings become `##` or `###`.
- A tracked task list belongs in a milestone description. A task list in another document or a comment is visual text, not Handoff checklist state.
- Images must be a standalone line. A file attachment uses a link whose URL begins with `file:`.
- A user mention is `@[Display Name](user:<id>)`; the id must come from `list_members`. An environment chip is `$UPPER_KEY` and only becomes a chip in project content when the key exists and the caller can read it.
- Never place a secret value in content. A chip names a variable; it does not reveal its value.

## Inputs to establish

1. The target surface: document, milestone description, scope entry or comment.
2. Project id and, for mentions, real member ids.
3. For uploads: file bytes/type within limits and an allowed surface.
4. The exact verified block list from references/guide.md.

## Workflow

1. Choose the surface and its length limit.
2. Write supported markdown in a logical heading hierarchy.
3. For a mention, resolve the id with `list_members`; for an env chip, use `list_environment_keys` to confirm the key.
4. For an image or file, call `upload_attachment`; on `pending`, call `complete_upload` with `uploadId`.
5. Submit the markdown through `create_document`, `update_document`, `create_scope_entry`, `update_scope_entry`, `create_comment`, `update_comment`, `send_message` or a milestone write.
6. Read the saved result with `get_document`, `get_milestone`, `list_comments` or `get_thread` and check the blocks survived.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `create_document` / `update_document` | Markdown max 64,000. Update replaces the whole body; send `expectedUpdatedAt`. |
| `upload_attachment` | Base64 bytes, filename, contentType, optional surface. Then embed the returned URL. |
| `complete_upload` | Poll a pending upload by `uploadId`; do not claim the image exists before it is accepted. |
| `list_members` / `list_environment_keys` | Resolve ids and key names before writing mentions or chips. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Use tables for comparisons, numbered lists for procedures, bullets for unordered facts, fenced code for commands and task lists only for milestone acceptance criteria.
- Bold labels, not whole paragraphs. Do not use heading levels to style font size.
- Link text should name its destination; do not paste long raw URLs.
- Markdown inside fenced code is literal text and will not become blocks.

## Validation

1. Read the created/updated object and confirm headings, tables, links, mentions and code survived.
2. Check character count before update; split content into linked documents rather than exceeding 64,000 characters.
3. Confirm visibility on documents: shared content is client visible.

## Failure handling

- approval_required / pending — Tell the person it awaits approval; do not say posted. — Complete upload before embedding.
- throttled — Wait `retryAfterMs`, reuse the same nonce for an identical retry. — Retry after the delay.
- stale update — Re-read the document and merge the human change. — Use the new `expectedUpdatedAt`.

## Common mistakes

| Bad | Good |
|---|---|
| Using `#` heading font sizing or raw HTML for layout | Use a semantic heading level or plain paragraph. |
| Writing a mention by display name only | Resolve the user id and write the full mention syntax. |
| Putting a secret after `$KEY` | Write only the key name; the person sets the value. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
