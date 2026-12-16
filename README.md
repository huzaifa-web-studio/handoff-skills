# Ultra Handoff Agent Skills

Agent skills that teach AI agents to use **Ultra Handoff** through its MCP server: projects, milestones, documents, diagrams, environment key structure, comments, messages, time and delivery workflows.

Each skill is an independent Agent Skill folder with a trigger-oriented `SKILL.md`, detailed references, templates, realistic worked examples and evaluation scenarios.

## Install

```bash
# one skill
npx skills add huzaifa-web-studio/handoff-skills --skill feature-development-workflow

# a workflow plus a companion
npx skills add huzaifa-web-studio/handoff-skills --skill project-planning --skill milestone-management

# everything, all detected agents, no prompts
npx skills add huzaifa-web-studio/handoff-skills --all

# list without installing
npx skills add huzaifa-web-studio/handoff-skills --list
```

Without the CLI, copy a skill folder such as `skills/documentation/documentation-master/` into `.agents/skills/` or `.claude/skills/`, keeping `SKILL.md` at its root and copying the sibling folders with it.

## Start here

| File | What it gives you |
|---|---|
| [`catalog/skills.md`](catalog/skills.md) | All 48 specialist skills plus the router, grouped by category |
| [`docs/discovery.md`](docs/discovery.md) | How an agent chooses and loads the right skills without loading everything |
| [`docs/agents-md.md`](docs/agents-md.md) | Ready-to-paste `AGENTS.md` section that makes agents route to these skills automatically |
| [`docs/skill-relationships.md`](docs/skill-relationships.md) | Which skills compose and which capabilities each needs |
| [`registry/tools.md`](registry/tools.md) | All 73 MCP tools with verified schemas and bounds |
| [`registry/capabilities.md`](registry/capabilities.md) | Feature → tool → input/output map |
| [`registry/gaps.md`](registry/gaps.md) | Operations MCP cannot perform and the honest alternatives |
| [`docs/evaluation.md`](docs/evaluation.md) | How the six-scenario evaluation suite works |

## What is included

- **Router:** `ultra-handoff-router` — picks the smallest useful set of skills for a request.
- **Documentation (6):** master, formatting, technical writing, linking, maintenance, review.
- **Diagramming (5):** master, creation, editing, types, best practices.
- **Environment (4):** variable management, configuration, security, documentation.
- **Communication (5):** messaging, task comments, mentions/notifications, project communication, decisions.
- **Project management (11):** design, planning, milestones, phases, tasks, assignment, dependencies, sprints, versions, reporting, file-change recording.
- **Software engineering (10):** architecture, requirements, API, database, code review, QA, bugs, release, deployment, security.
- **Cross-tool workflows (7):** project setup, feature development, documentation, technical decisions, bug investigation, feature release, completion.

Plus the original `handoff-delivery` skill, which remains available.

## Important product boundaries taught by the skills

- There is **no delete tool**. Archive/restore, withdraw, unlink and edits are the supported alternatives.
- There are **no Task, Sprint, Phase or Version entities**. Milestones carry `phaseNumber` and `version` labels; steps are scope entries and checklist items; dependencies are prose.
- MCP **never reveals environment values**. Agents declare key names and notes; a person sets the value in Handoff.
- MCP does **not edit code, run tests, deploy, inspect logs, manage members or read secrets**. Coding agents can report changed files for the staff-only Files changed tab with `record_milestone_file_changes`; that records metadata only and has no MCP read-back.
- A write is complete only when its result reports `executed`. Pending approval and throttling are not success.

These boundaries are verified against `ultra-handoff` commit `1c2a4cf`; see [`registry/README.md`](registry/README.md).

## Validate

```bash
python3 scripts/validate_skills.py
```

Checks all 49 skill folders, required files and frontmatter, local links, catalog consistency and six-level evaluation coverage with only registered tools expected.
