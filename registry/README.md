# Registry provenance

- Product repository: `ultra-handoff`
- Verified commit: `1c2a4cf`
- Verification date: 2026-12-15
- Interface source: runtime capture of all `server.registerTool` definitions under `apps/mcp/src/tools/*.ts` (Zod v4 JSON Schemas, descriptions and annotations).
- Behaviour source: MCP handlers plus `apps/api` routes/services, rich-text converter/tests and product documentation. Where docs and code disagreed, code won.

Files:

- `tools.json` — all 73 tool schemas and descriptions; authoritative for names, required/optional fields and bounds.
- `tools.md` — readable rendering of the same.
- `capabilities.md` — feature → tool → input/output map and cross-cutting use cases.
- `gaps.md` — operations with no MCP tool and the honest alternative.

Refresh procedure when the product changes: capture tool definitions from the MCP source again, update the commit/date, diff tool names and schemas, re-run `python3 scripts/validate_skills.py`, and update any skill whose example or rule no longer matches. Do not copy tool lists from product documentation without checking the source: the docs still mention retired names such as `set_milestone_status`, `reply_to_comment`, `approve_scope` and `approve_delivery`, while the current server folds those operations into other tools or omits them.
