# Handoff skills

Agent skills for working inside Handoff through its MCP server. Install once, then ask your agent to plan a project, start a milestone, test it, deploy it or hand it to someone else.

The skill is written for two readers: an agent doing the work, and a person or employee who has to follow, resume and accept it. It assumes the agent can write fast and the human cannot read fast, and it optimises for the second one.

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
| `handoff-delivery` | Plan, build, test, deploy and hand over client work in Handoff, with a gated status sequence, a Definition of Ready, outcome-sized milestones, blocker and environment requests, a deployment runbook and one verification report per milestone |

## What makes it different from a task list

- **A gate, not a suggestion.** Twelve ordered steps. The status write to `in_development` must return `executed` before a single file is edited, and `in_testing` lands before the verification pass, not after.
- **A run contract.** The person's prompt decides whether the agent stops after one milestone or chains them. Either way every gate runs, and continuous mode stops itself at the first readiness failure, blocker, open change request or phase boundary.
- **Planning like a project manager.** Discovery, artifact scaling by project size, dependency graph and critical path, risk register, discovery milestones, and estimates weighted by verification cost rather than typing speed.
- **Records with a place for everything.** Brief, spec, decision record, milestone, test report, deployment report, release notes, post-incident note, handover, decision, blocker, environment request and weekly client update.
- **Checkbox discipline.** `- [ ]` lives in a milestone description and nowhere else, because those are the only boxes Handoff tracks. Everything else is a table, a list or prose.
- **Blockers and drift with a protocol.** Eight blocker categories, one comment with options and a default, and a change request the moment new scope appears.
- **Environments without secrets.** The agent declares key names, notes and restrictions. Values are set by a person in the app and never travel through chat.
- **Deployment as a milestone.** Production readiness, a runbook with exact commands, migrations in expand-then-contract order, a smoke set, a rollback that is verified or honestly marked untested, and a deployment report.
- **An employee can pick it up.** Every milestone can carry a human pickup contract: what to read, the branch, the command, the first health check, who to ask and what not to do.

## Files

| File | Read it when |
| --- | --- |
| `handoff-delivery/SKILL.md` | Always. The router and the gate |
| `handoff-delivery/references/gates.md` | Before the first write, or when a transition is in doubt |
| `handoff-delivery/references/planning.md` | Planning, sizing, sequencing, risks, estimation |
| `handoff-delivery/references/milestone-design.md` | Writing one milestone, or picking a shape for a work type |
| `handoff-delivery/references/execution.md` | Starting, building, freezing or handing over |
| `handoff-delivery/references/qa.md` | Deciding what to verify and what counts as evidence |
| `handoff-delivery/references/deployment.md` | Planning a release, going live, rolling back |
| `handoff-delivery/references/environments.md` | Declaring environments, keys and access requests |
| `handoff-delivery/references/blockers.md` | Something is stuck, ambiguous, or the scope changed |
| `handoff-delivery/references/checklists.md` | Deciding whether something should be a checkbox |
| `handoff-delivery/references/records.md` | Writing a brief, spec, report, comment or change request |
| `handoff-delivery/references/agency-ops.md` | Client cadence, intake, acceptance, onboarding an employee |
| `handoff-delivery/references/tool-cookbook.md` | Choosing a tool, or checking an argument or a result rule |
| `evals/evals.json` | Checking that the skill still behaves |

## Requirements

The skill only describes how to use the tools. It does not install them, and it cannot create a workspace, a scope or a value that the server does not allow. It needs the Handoff MCP server connected, and it verifies that with `get_agent_context` before doing anything else.
