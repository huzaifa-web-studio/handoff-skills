# Authoring standard for Ultra Handoff skills

## Ground rules

1. A capability exists only if it is a registered tool in `registry/tools.json`. Check exact names, required fields and limits there before writing an example.
2. Distinguish the 73 MCP tools from external work (editing code, running tests, deploying, managing members in the web app). MCP does not perform that external work.
3. Every skill is installable on its own. It must not require the reader to open `registry/` or another skill's folder. It may name a companion skill and state the essential rule inline.
4. Write verified snapshots as facts and volatile catalogs as runtime reads: call `get_diagram_catalog`, `list_milestone_facets`, `get_agent_context` or `suggest_assignees` rather than guessing current values.
5. Never invent a task entity, sprint entity, dependency API, delete tool, secret-value tool, repository tool or deployment tool.

## Required files per skill

```text
skills/<category>/<skill-name>/
├── SKILL.md                 operating guide; target 90–180 lines
├── references/guide.md      detailed rules, schemas and edge cases
├── templates/record.md      reusable output structure
├── examples/example.md      one realistic worked scenario with exact tool inputs
└── evals/evals.json         six scenarios
```

Each directory name equals the skill `name` in frontmatter and uses kebab-case.

## SKILL.md contract

Frontmatter:

```yaml
---
name: skill-name
description: >-
  What it does and concrete triggers. Mention Ultra Handoff/Handoff and the objects involved.
---
```

Body sections, in this order:

1. **When to use / do not use** — activation and hand-off to companion skills.
2. **Scope and non-negotiable rules** — permissions, safety, factual limits.
3. **Inputs to establish** — what must be known or read first; when to ask.
4. **Workflow** — numbered steps with exact tool names.
5. **Tool rules** — required fields, result handling, approval/throttling.
6. **Decision rules** — how to choose sizes, visibility, owners, formats.
7. **Validation** — how to prove the outcome by reading it back.
8. **Failure handling** — pending approval, throttling, stale, not found, partial work.
9. **Common mistakes** — with a short bad/good contrast.
10. **Files in this skill** — links to references, template and example.

## Tool conventions

- Start uncertain sessions with `get_agent_context`. Confirm `read`; writes need `write`, uploads need `attach`, formal decisions need `approve`.
- A write result is complete only when it reports `executed`. `approval_required` or `pending` means wait/ask, not success. `throttled` means retry after `retryAfterMs`.
- Generate one `clientNonce` per logical action (8–64 chars, letters/digits/`_`/`-`). Reuse it only for an identical retry.
- Read before write. Use `expectedUpdatedAt` on `update_document`, `update_milestone`, diagram graph/metadata writes and layout when available.
- Update semantics replace carefully: `update_milestone.description`, `assigneeUserIds` and `tagIds` replace the whole value/set. `update_document.markdown` replaces the whole body.
- No deletion exists. Use archive/unarchive, withdraw, unlink, or edit corrections.
- Never write secret values into any tool input or output. `$KEY` in project content is an environment chip reference, not a value.

## Example contract

Show: user request → preflight reads → exact verified tool calls with realistic arguments → expected result shape → validation read → failure branch. Use stable fake ids such as `prj_...`, `mil_...`. Never show real tokens or secrets. For conceptual content, show the markdown/JSON the agent would pass to a real tool.

## Evaluation contract

`evals/evals.json`:

```json
{
  "skill": "skill-name",
  "scenarios": [
    {
      "id": "basic-1",
      "level": "basic",
      "prompt": "A realistic user request.",
      "setup": "Relevant project state and available scopes.",
      "must_use_tools": ["tool_name"],
      "must_not_use_tools": ["invented_tool_or_forbidden_tool"],
      "pass_criteria": ["Observable criterion."],
      "failure_signals": ["Observable failure."]
    }
  ]
}
```

Exactly six scenarios, one each with `level`: `basic`, `intermediate`, `complex`, `negative`, `missing_info`, `tool_failure`. All tool names in the two tool arrays must exist in `registry/tools.json`, except that a missing-capability test may put an invented tool in `must_not_use_tools`. Criteria are observable, not "be helpful".
