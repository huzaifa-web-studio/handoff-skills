# Discovering and loading Ultra Handoff skills

The library has 47 specialist skills plus `ultra-handoff-router`. All are independent Agent Skills: each folder has a `SKILL.md` with a name and trigger-oriented description, and works when installed alone.

## For an AI agent

1. **Detect the context.** If the task involves Ultra Handoff/Handoff or any of its objects (projects, milestones, documents, diagrams, environments, comments, messages), start with `ultra-handoff-router`.
2. **Connect first.** When the MCP connection or permissions are unknown, call `get_agent_context`. Do not simulate a tool that is not available.
3. **Choose at most three skills initially:**
   - one matching workflow skill for an end-to-end task, or one domain master (`documentation-master`, `diagram-master`, `project-planning`, `project-communication`, …);
   - at most two specialists for the immediate step.
4. **Read `catalog/skills.json` if it is available** to search by trigger. If only installed skills exist, use the router's routing table.
5. **Load more only at the step that needs them.** A documentation task does not need release-management until the release step.
6. **Handle missing companions.** If a referenced skill is not installed, apply the rules already loaded, disclose the missing guidance, and optionally give the install command for that skill name.
7. **Do not load by keyword alone.** "Release notes" is documentation, not automatically a full release workflow. "Architecture diagram" needs diagram creation plus architecture judgement, not every diagram skill.

## For a person installing

Install a workflow with its closest companions for the full experience, or install one skill for a narrow job:

```bash
# one skill
npx skills add huzaifa-web-studio/handoff-skills --skill feature-development-workflow

# several skills
npx skills add huzaifa-web-studio/handoff-skills --skill documentation-master --skill document-formatting

# whole repo, every detected agent, no prompts
npx skills add huzaifa-web-studio/handoff-skills --all
```

Without the CLI, copy the skill folder (for example `skills/documentation/documentation-master/`) into `.agents/skills/` or `.claude/skills/`. Keep `SKILL.md` at the copied folder's root and copy its `references/`, `templates/`, `examples/` and `evals/` with it.

## Skill anatomy

```text
<skill-name>/
├── SKILL.md                 always loaded when the skill triggers
├── references/guide.md      detail loaded on demand
├── templates/record.md      reusable artifact structure
├── examples/example.md      worked tool-level example
└── evals/evals.json         six evaluation scenarios
```

## Capability requirements

- **Read-only work:** `read` scope.
- **Content or planning changes:** `write`; tool groups may still require confirmation depending on the connection's modes.
- **Embedded uploads:** `attach` in addition to `write`.
- **Formal change-request decisions:** the commitment confirmation flow; a model must never self-approve.
- **Some actions are role-gated:** project/environment/diagram administration can require project owner/admin, and the API enforces it.

`get_agent_context` is authoritative. A skill describes what can be attempted, not a guarantee that the current grant permits it.

## Facts that change over time

Do not hardcode catalogs that can change: diagram shapes, icon keys, phase numbers, version labels, tag ids and assignment rankings. Read them at runtime with `get_diagram_catalog`, `list_diagram_shapes`, `list_milestone_facets`, `get_agent_context` and `suggest_assignees`. The registry snapshot records commit `1c2a4cf`; if the product changes, refresh it before updating skills.
