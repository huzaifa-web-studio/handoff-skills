---
name: ultra-handoff-router
description: Route any request that involves Ultra Handoff (Handoff) projects, milestones, scope, documents, diagrams, environments, comments, messages or project planning to the right specialist skills. Use at the start of a Handoff task when the request spans several objects or when it is unclear which specialist skill applies. Do not use it for unrelated general coding questions that do not touch Handoff.
---

# Ultra Handoff router

You are working inside **Ultra Handoff**, a project delivery application whose MCP server exposes 73 tools. This skill chooses the smallest useful set of specialist skills. It does not replace them.

## When to use

- The user asks for work in a Handoff workspace or names a project, milestone, document, diagram, environment or conversation.
- A request crosses categories, for example "plan this feature and document its architecture".
- The user asks what can be done with Handoff or why an operation is unavailable.

## Scope and non-negotiable rules

- First call `get_agent_context` when the connection, person, scopes or approval modes are unknown. If the tool is absent, stop and tell the user to connect the Handoff MCP server.
- Use only registered tools. The verified list and parameters are in the product's MCP server; common examples are `list_projects`, `get_project`, `list_milestones`, `get_milestone`, `create_document`, `update_milestone`, `create_comment`, `send_message`, `get_diagram_catalog` and `get_agent_context`.
- A write is complete only when its result reports `executed`. `approval_required` and `pending` mean the person still has to approve. `throttled` means retry after `retryAfterMs`.
- Read before write. Never delete: no delete tool exists. Use archive/restore, withdraw, unlink or a corrective edit where available.
- No tasks, sprints, phases or versions exist as independent entities. Milestones carry `phaseNumber` and `version`; work steps are scope entries and checklist items; dependencies are prose. Do not invent a tool for them.
- No MCP tool edits code, runs tests, deploys, reads secrets, or manages workspace members. Say so instead of pretending.
- Never place a secret value in a prompt, tool argument, document, comment or message. Refer to environment keys by name.
- Ask only questions that change the result. State assumptions separately from confirmed facts.

## Inputs to establish

1. Workspace identity and permissions from `get_agent_context` (when available or when uncertain).
2. Project id: search with `list_projects` or `search`; never guess an id.
3. Target object ids (milestone, document, diagram, environment, conversation).
4. Whether the user wants a plan, a read-only answer, a draft or an executed write.

## Workflow

1. **Classify the request** with the routing table below.
2. **Check access and live state** with the smallest read calls that answer the question.
3. **Load one to three specialist skills.** Prefer a workflow skill plus at most two specialists. Do not load the whole catalog.
4. **Load companion skills named by the specialist** only when the step needs them.
5. **Execute and verify** using the specialist's workflow. Read the object back when the tool result alone does not prove the end state.
6. **Report** what changed, what is waiting for approval, and what remains external to Handoff.

### Routing table

| Request | Load first | Add when needed |
|---|---|---|
| Set up a new project from an idea | `new-project-setup` | `project-design`, `project-planning`, `requirements-engineering`, `software-architecture`, `diagram-creation` |
| Format, write or review a document or spec | `documentation-master` | `document-formatting`, `technical-documentation`, `documentation-review`, `documentation-linking`, `documentation-maintenance` |
| Create, change or lay out a diagram | `diagram-master` | `diagram-creation`, `diagram-editing`, `diagram-types`, `diagramming-best-practices` |
| Add environment names, plan config, avoid secret leaks | `environment-variable-management` | `environment-configuration`, `environment-security`, `environment-documentation`, `deployment-planning` |
| Discuss a milestone, send a channel update, write comments | `project-communication` | `project-messaging`, `task-comments`, `mentions-and-notifications`, `decision-management` |
| Plan features, milestones, phases, owners, releases | `project-planning` | `project-design`, `milestone-management`, `phase-management`, `task-management`, `task-assignment`, `dependency-management`, `project-version-management`, `sprint-management` |
| Report status or progress | `project-status-reporting` | `time`-backed reporting is not a skill; use `get_project_time` / `get_milestone_time` |
| Record which files changed for a milestone | `file-change-recording` | `milestone-management`, `feature-development-workflow` |
| Architecture, API, schema, test, code review, security, release, deployment | the matching software-engineering skill | `documentation-master`, `diagram-master`, `testing-and-qa` |
| Scope changed mid-work | `decision-management` | `technical-decision-workflow`, `change-request` tools via that skill |
| Bug report | `bug-investigation` | `bug-investigation-workflow`, `testing-and-qa` |
| Ship a feature | `feature-release-workflow` | `release-management`, `deployment-planning`, `testing-and-qa`, `project-communication` |
| Finish and hand over | `project-completion-workflow` | `documentation-review`, `project-status-reporting` |

Use `catalog/skills.md` when installed from the repository. When only individual skills were installed, rely on this table and ask the user to install the named companion skill if its guidance is missing.

## Decision rules

- **Question vs action:** "Can we…", "what do you think…" and "explain…" are read/advice tasks until the user asks for a change.
- **Artifact scale:** a one-question lookup needs no workflow skill. A new project or release needs one. A multi-object build needs the matching workflow plus only the specialists whose steps it actually reaches.
- **Missing capability:** consult the gap rules in the specialist. If no tool exists, say which operation is unavailable and propose the closest supported record, clearly labelled as a convention.
- **Ambiguity:** if two projects or milestones could match, read `list_projects` / `list_milestones` and ask which one; do not pick by recency unless the user said "the latest".

## Validation

- Confirm every created or updated id by reading it back when the write result does not include the changed fields.
- Check returns against the requested outcome: object exists, visibility is correct, links point where intended, and no secret value was written.
- List pending approvals separately from completed work.

## Failure handling

- **Missing MCP tools:** stop, explain the server is not connected, and do not simulate calls.
- **Permission refusal:** report the missing scope or access and what an admin must change; do not ask for a different route around it.
- **Approval pending:** tell the user where to approve and keep the nonce for an identical retry only.
- **Stale write:** re-read, reconcile the human edit, then retry with a fresh nonce and current `expectedUpdatedAt`.
- **Partial multi-step failure:** list completed steps and resume from the first incomplete step after a fresh read.

## Common mistakes

| Bad | Good |
|---|---|
| Loads all 49 skills and dumps their checklists | Loads one workflow plus the specialist for the current step |
| Calls an invented `create_task` or "sets a secret" | Uses a milestone checklist item and declares only the key name; a person sets the value |
| Reports a comment as posted when the result said `approval_required` | Says "draft awaiting your approval" and stops |

## Files in this skill

- [references/discovery.md](references/discovery.md) — how to choose skills when only part of the library is installed.
- [examples/example.md](examples/example.md) — a routed, cross-category request.
- [evals/evals.json](evals/evals.json) — routing evaluations.
