# Add Ultra Handoff guidance to AGENTS.md

The skills already teach an agent how to use Ultra Handoff, but the agent still has to notice a task is a Handoff task and remember to route through the skills. Pasting the block below into your project's `AGENTS.md` (or `CLAUDE.md`, or your tool's equivalent rule file) makes that routing and safety behaviour automatic.

Keep the block short: `AGENTS.md` is loaded into every session, so this is a trigger and a guardrail, not a second manual.

## Paste into AGENTS.md

```markdown
## Ultra Handoff

When a request involves Ultra Handoff (Handoff) or any of its objects — projects,
milestones, scope, documents, diagrams, environments, comments, messages, time,
or delivery workflows — start by loading the `ultra-handoff-router` skill.

Skill loading:
- Load the router first, then the smallest useful set: one workflow or domain
  master, plus at most two specialists for the current step.
- Load more skills only when a later step needs them. Never load the whole
  catalog or dump skill checklists.
- Use `catalog/skills.json` (if available) or the router table to find skills by
  trigger, not by keyword alone. "Release notes" is a documentation task until a
  release workflow is actually requested.
- If a referenced companion skill is not installed, apply the rules already
  loaded, say the guidance is missing, and name the skill that would add it.

Connection and permissions:
- When the MCP connection, user, scopes, or approval modes are unknown, call
  `get_agent_context` first. It is authoritative; a skill describes what may be
  attempted, not a guarantee the current grant allows it.
- If a Handoff tool is missing, stop and say the Handoff MCP server is not
  connected. Never simulate, invent, or "assume" a tool call or its result.
- Use only registered Handoff tools. MCP does not edit code, run tests, deploy,
  read secrets, manage workspace members, or delete anything. State the gap and
  offer the closest supported record instead of pretending.

Write safety:
- Read before write. Pass `expectedUpdatedAt` on updates that accept it.
- A write is complete only when the tool result reports `executed`.
  `approval_required` or `pending` means tell the user it is awaiting approval;
  `throttled` means retry after `retryAfterMs`. Never report pending work as done.
- Generate one `clientNonce` per logical action and reuse it only for an
  identical retry.
- Updates replace whole values: `update_milestone.description`,
  `assigneeUserIds`, `tagIds`, and `update_document.markdown` overwrite what was
  there. Re-read first and send the full intended value.
- There is no delete tool. Use archive/unarchive, withdraw, unlink, or a
  corrective edit. Never self-approve a formal change-request decision.
- Never put a secret value in a prompt, tool argument, document, comment, or
  message. Refer to environment keys by name; a person sets the value.
- There are no Task, Sprint, Phase, or Version entities. Milestones carry
  `phaseNumber` and `version`; work steps are scope entries and checklist items;
  dependencies are prose.

Working style:
- Question vs action: "can we", "what do you think", and "explain" are
  read/advice tasks until the user asks for a change.
- Read volatile catalogs at runtime with `get_agent_context`,
  `get_diagram_catalog`, `list_diagram_shapes`, `list_milestone_facets`, and
  `suggest_assignees`; never hardcode them.
- Ask only questions that change the result. Separate assumptions from confirmed
  facts, and report changed items, pending approvals, and external work
  separately.
```

## Where to put it

| Agent / tool | File |
|---|---|
| OpenCode, Codex and AGENTS.md-compatible agents | `AGENTS.md` at project root or in the global config directory |
| Claude Code | `CLAUDE.md` |
| Cursor | `.cursor/rules/ultra-handoff.mdc` (or `AGENTS.md` if your setup reads it) |
| Other | your tool's always-on project instructions file |

Install the skills themselves first so the router and specialists exist:

```bash
npx skills add huzaifa-web-studio/handoff-skills --all
```
