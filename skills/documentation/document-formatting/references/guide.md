# Document Formatting — reference guide

Use with `SKILL.md`. Tool facts below match the registry snapshot for `ultra-handoff@1c2a4cf`; volatile catalogs must still be read at runtime.

## Verified block support

| Element | Markdown | Notes |
|---|---|---|
| Heading | `#` to `####` | Documents clamp deeper levels to `####`; comments use `##`/`###` profile. |
| Paragraph | plain text | Blank line between paragraphs. |
| Bold / italic / strike | `**bold**`, `*italic*`, `~~strike~~` | Inline marks. |
| Inline code | `` `code` `` | Inline only. |
| Link | `[text](https://...)` | URL sanitizer applies. |
| Bullet / ordered list | `- item`, `1. item` | May contain supported inline marks. |
| Task list | `- [ ] item`, `- [x] item` | Interactive tracking only in the milestone description checklist. |
| Blockquote | `> text` | Not a callout/admonition. |
| Fenced code | triple backticks with optional language | Preserved as code block/lines. |
| Table | GFM pipe table | Header separator row required. |
| Horizontal rule | `---` | Visual separator. |
| Image | `![alt](url)` on its own line | Use URL from `upload_attachment`. Inline image syntax is not a block image. |
| File attachment | `[name](file:url)` | `file:` URL from upload. |
| User mention | `@[Name](user:<id>)` | Resolved by id. |
| Environment chip | `$UPPER_KEY` | Project context only; valid/readable key only. |

No evidence supports underline, text colour, callouts, Mermaid, arbitrary HTML, embedded videos or raw Plate JSON. Executable HTML tags are stripped before conversion. `kind` on a document is free text up to 32 characters; common values are `requirement`, `note`, `reference` and `test`.

## Upload limits from the tool schema

Images: PNG or JPEG up to 5 MB. Other files: PDF, Office, text or ZIP up to 10 MB. `upload_attachment` accepts `filename`, `contentType`, `dataBase64` and optional `surface` (for example `project`, `channel`, `comment`). Treat a returned pending upload as unfinished until `complete_upload` verifies it.

## Result contract reminder

- Writes are complete only on `executed`; pending approvals and throttles are not success.
- Read before write, preserve existing content, and use `expectedUpdatedAt` on guarded updates.
- No MCP tool reveals environment values, runs repository commands, deploys software or deletes resources.
- Shared documents and most content writes are client visible. Say what you changed and what remains unverified.
