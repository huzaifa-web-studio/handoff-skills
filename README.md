# Handoff skills

Agent skills for working inside Handoff through its MCP server. Install once, then ask your agent to plan a project or start a milestone.

## Install

```bash
npx skills add huzaifa-web-studio/handoff-skills --skill handoff-delivery
```

Install for every project on the machine:

```bash
npx skills add huzaifa-web-studio/handoff-skills --skill handoff-delivery --global
```

Install for every detected agent without prompts:

```bash
npx skills add huzaifa-web-studio/handoff-skills --skill handoff-delivery --all
```

List what is available in this repo without installing:

```bash
npx skills add huzaifa-web-studio/handoff-skills --list
```

## What is included

| Skill | What it does |
| --- | --- |
| `handoff-delivery` | Plan and run client work in Handoff so a human can keep up: outcome-sized milestones, readable briefs, acceptance checklists, test reports, honest statuses, change requests and handover comments |

The skill teaches the planning shape and the execution loop, and it uses the Handoff MCP tools directly: `create_project`, `create_milestone`, `create_document`, `update_milestone`, `toggle_checklist`, `create_comment`, `create_change_request` and the rest.

## Requirements

The skill only describes how to use the tools. It does not install them.

Connect the Handoff MCP server first:

1. Open Handoff and go to Settings, Agents.
2. Create a personal key, or approve the OAuth client.
3. Point your client at the workspace URL shown on that page.
4. Confirm `get_agent_context` works before using the skill.

## Update and remove

```bash
npx skills update handoff-delivery
npx skills remove handoff-delivery
```

## Repository layout

```
handoff-skills/
└── handoff-delivery/
    ├── SKILL.md
    ├── references/
    │   ├── planning.md
    │   ├── execution.md
    │   ├── records.md
    │   └── tool-cookbook.md
    └── evals/
        └── evals.json
```

Each skill keeps `SKILL.md` at the root of its own folder. Add another skill by adding another folder beside `handoff-delivery`, then install it with its name.

## License

MIT. See `LICENSE`.
