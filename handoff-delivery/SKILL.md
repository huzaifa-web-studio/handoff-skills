---
name: handoff-delivery
description: 'Plan, build, test, deploy and hand over client work in Handoff from an AI agent, the way a senior project manager would, so a human or an employee can follow it, resume it and accept it. USE WHEN someone says "plan this project", "scope this", "write the spec", "estimate this", "break this into milestones", "start working", "build the next milestone", "test this", "deploy this", "release it", "go live", "we need env vars", "this is blocked", or "hand this off". Also use whenever a Handoff MCP tool is available and the task involves projects, milestones, scope, delivery, testing, deployment or approvals, even if the person never says "Handoff". Enforces a gated status sequence, a Definition of Ready, outcome-sized milestones, honest statuses, blocker and environment requests, a deployment runbook, and one verification report per milestone.'
---

# Handoff Delivery

Handoff is a client-facing delivery record: what was agreed, what was built, what was proven, and what a client accepted. This skill is how an agent plans, executes, verifies, deploys and hands off inside it.

The purpose is not to produce more artifacts. It is to close the gap between what the agent did and what a human can understand, resume and sign off. An agent can write a thousand lines in minutes; a person can only review a small, clear story at a time. Everything below optimises for that person.

## The one rule

**If a human cannot read a milestone in two minutes and know what changed, how it was verified, how to deploy it and what is left, the milestone is wrong.**

That rule decides granularity, records, status and comments. When in doubt, make the unit smaller and the evidence clearer.

## Install and connect

This skill needs the Handoff MCP server. Nothing works without it.

- Put this folder in `.agents/skills/handoff-delivery/` (OpenCode) or `.claude/skills/handoff-delivery/` (Claude Code). For one person, a global skills folder works too.
- Connect the server from Handoff, Settings, Agents. Create a personal key or approve the OAuth client, then point the client at the workspace URL shown there.
- Verify with `get_agent_context`. It returns the person, the workspace, the granted scopes, the approval mode per tool group, the daily budget and the identity catalog.
- If `get_agent_context` is missing, stop and tell the person to connect the server. Do not pretend to use Handoff.

Read the mode map before acting. A write can run immediately, return `approval_required`, or be blocked. Never describe a write as done unless the result says `executed`.

## Declare the run contract

Before any work, decide how far this session goes and say so in one line.

| The person said | Contract | Behaviour |
| --- | --- | --- |
| Names one milestone, or "start on X" | `single` | One milestone, full gate, hand over, stop |
| "Build the whole project", "keep going", "finish the phase" | `continuous` | Chains milestones, every gate still enforced, three lines of report at each handover |
| Nothing, or ambiguous | `checkpoint` | One milestone, report, stop, and state the assumption |

Ambiguity is never permission. Continuous needs a word that means continue, and it stops itself at a phase boundary, a blocker, an open change request or a Definition of Ready failure. Full rules: `references/gates.md`.

## The gate

Twelve steps, in order. Full version with pass conditions, resume points, transitions and the Definition of Ready: `references/gates.md`.

| Gate | Call | Hard rule |
| --- | --- | --- |
| G0 | `get_agent_context` | Once per session. If writes are blocked, reads only. |
| G1 | `get_milestone_board` | Pick exactly **one** milestone, respecting dependencies. |
| G2 | `get_milestone` | Once. Capture checklist ids, `branchName`, `updatedAt`, lock, open change requests. |
| G3 | Definition of Ready | Eight checks. Fail one, stop and record why. |
| G4 | `update_milestone` → `in_development` | Must return `executed` **before a single file edit**. |
| G5 | `git checkout` + `start_timer` | The branch from the record, never an invented one. |
| G6 | Build | Small commits, one reason each. |
| G7 | `update_milestone` → `in_testing` | **Before** the verification pass, not after. |
| G8 | Verify + `create_document` `kind: test` | Commands, results, observations, gaps. Linked. |
| G9 | `toggle_checklist` | `checked: true`, only for what you observed. |
| G10 | `update_milestone` → `ready` | With `expectedUpdatedAt`. `done` only when acceptance was delegated. |
| G11 | One `create_comment` + `stop_timer` | Three lines plus a link, then report or continue. |

G4 and G7 are the ones agents skip under pressure. They are the two that make the record true.

## Pick the mode

| The person says | Mode | Go to |
| --- | --- | --- |
| "Plan this", "scope this", "write the spec", "estimate it" | Plan | `references/planning.md` |
| "Start working", "build the next one", "continue", "fix this" | Execute | `references/execution.md` |
| "Test it", "prove it", "does it work" | Verify | `references/qa.md` |
| "Deploy it", "release", "go live", "ship it" | Release | `references/deployment.md` |
| "We need env vars", "the key is missing" | Environments | `references/environments.md` |
| "This is stuck", "we are waiting on", "it broke" | Blocked | `references/blockers.md` |
| "Where are we", "what is left", "review the plan" | Report | `references/tool-cookbook.md` (reads) |
| "This changed", "client wants more", "new feature mid-build" | Drift | Change request, `references/blockers.md` |
| Vague request with no project yet | Plan, starting with expansion | `references/planning.md` |

Every mode writes records. A plan that exists only in chat is not a plan in Handoff, and work that leaves no report is invisible to the client.

## Plan like a project manager

Full method, sizing tables, sequencing, risk and estimation: `references/planning.md`. Milestone anatomy and templates by work type: `references/milestone-design.md`.

1. **Expand the request, five questions at most.** Outcome, users, must-have, what exists, who accepts. Ask only what changes the plan. If they gave enough, do not ask; write assumptions into the brief instead.
2. **Create or reuse the project.** Reuse when it exists. Give it identity (`avatarKind` plus `avatarIcon`, `avatarEmoji` or `avatarColor`, or a `logo`), a 300 character description and the delivery links you know. Never invent a URL.
3. **Write the brief** as a `requirement` document, `shared` when the client should read it. Goal, definition of done, who uses it, must-have, later, constraints, out of scope, assumptions, open questions. Under a page.
4. **Scale the artifacts to the project.** A one-week flow gets a brief and 3 to 5 milestones. A medium product adds a spec, a dependency table, a risk register, an environment matrix and a release plan. Do not bury a small job in documents.
5. **Size by outcome, not by steps.** A small project gets 3 to 8 milestones. A medium one gets 8 to 15 in 2 to 4 phases. Never one milestone per file, endpoint or component.
6. **Write each milestone** with an outcome title, context, definition of done, a 3 to 7 item `- [ ]` acceptance checklist, technical notes, dependencies, and an agent execution contract: likely files, commands to run, and how to prove it.
7. **Sequence explicitly.** Put the dependency order and the critical path in the plan, so nobody has to guess which milestone is next.
8. **Link the records.** Brief is a shared requirement. Per milestone evidence is a document linked to it. Do not use scope entries for new work.
9. **Present the plan before mass creation.** Phase list, milestone names, the first checklist, assumptions, open questions. Then create.

A milestone is the right size when it can be built on one branch, verified in one pass, and accepted or rejected on its own. If two always ship together, merge them. If one needs more than roughly two agent sessions, split it by user-visible outcome. If it cannot be verified, it is not a milestone.

## Execute like an engineer

Full loop, branch and commit rules, verification matrix: `references/execution.md`.

1. **Pick from the board**, one milestone, dependencies respected.
2. **Read once**, keep the checklist ids, branch, lock state and `updatedAt`.
3. **Pass the Definition of Ready**, or stop.
4. **Move to `in_development`** and wait for `executed`.
5. **Branch from the record**, then start the timer.
6. **Build in small commits**, conventional messages, tests with the behaviour.
7. **Freeze and move to `in_testing`.** Then verify with the repo's own commands, plus the checks a human would ask for: empty state, long input, permission denied, slow network, mobile width, double submit.
8. **Write the test report** before the status leaves testing. It is the evidence a reviewer reads instead of re-running everything.
9. **Tick only what you observed**, using the ids from the read.
10. **Move to `ready`**, hand over in one comment, stop the timer.
11. **Record file changes** before the final reply: call `record_milestone_file_changes` for the milestone, grouping the files you actually changed under a shared plain-language reason, with one sentence per file and no code, function names or line numbers. Use `append`; use staff-only wording and never put secrets in it. If no files changed, skip it. This fills the staff-only Files changed tab and does not replace the test report or handover comment.

## Record file changes

At handover, before the final reply, fill the milestone’s staff-only Files changed tab with `record_milestone_file_changes`. Group files by the shared reason that caused the change, not by folder or extension. Each file needs its repository-relative path, change type (`added`, `modified`, `deleted`, `renamed`) and one plain-language sentence a non-engineer can understand. Do not include code, diffs, function names or line numbers. Default to `mode: "append"` so earlier reports remain. A result is done only when it reports `executed`; pending approval or throttling is not done. There is no MCP read-back for this tab, so never claim you inspected the saved display. Limits: 50 groups, 200 files per group, 500 files total.

## Test and release

`references/qa.md` for the evidence standard, `references/deployment.md` for go-live.

- Testing is proof, not a formality. A report that says "tests pass" proves nothing. List the command, the count and one behaviour you saw.
- Deployment is a milestone, not an afterthought. It has a runbook, a readiness checklist, a smoke test, a rollback and a post-deploy report.
- `done` is not "deployed". `done` is "accepted". Production being green is evidence for the report, not the acceptance itself.
- The release report names the commit, the environment, the checks, the smoke test and what to watch afterwards.

## When it is blocked, or needs something

`references/blockers.md` for blockers and drift, `references/environments.md` for keys and access.

- **Blocked** means a decision or an external change. Set `blocked` with a specific `statusNote`, post one comment with the exact question and two or three options with consequences. Then stop building that milestone.
- **Drift** means new scope. `create_change_request` with the delta, the reason and the impact. Wait for the decision before building it.
- **Missing key** means `create_environment` and `create_environment_variable` declare it, then one comment: what it is, what it is for, where to get it, what is blocked without it. Values are filled in the app by a person; they never travel through chat.
- Never idle in `in_development` while waiting for an answer.

## Record rules

Templates for every record: `references/records.md`. Where checkboxes belong: `references/checklists.md`.

**Documents.** One project brief, one test report per milestone, a deployment report per release, a spec or architecture note when the project is big enough. Kinds are `requirement`, `test`, `review`, `note`, `reference`. Use `shared` when the client should read it, `internal` for staff only.

**Checklists.** `- [ ]` lines belong in a milestone description: acceptance criteria, plus a `## Go-live` block on release milestones. Those are the only boxes that are tracked, so never put them in a brief, a report or a comment. Each item is an observable outcome, not a step the agent takes. Three to seven is a good milestone. Never tick before the evidence exists.

**Comments.** One when a decision is made, one at handover, one when blocked. No commit-by-commit narration, no restating the diff, no praise.

**Statuses.** A status is a promise to a reader. `ready` means verified. `done` means accepted, and the report exists. Never mark `done` on the agent's own judgement alone unless the person explicitly asked for it.

## Tool discipline

Full map, exact arguments and result handling: `references/tool-cookbook.md`.

- Read first, write second, verify third. `approval_required` or `pending` is not a completed action.
- Every write carries a unique `clientNonce`. Reuse it only to retry that same action.
- Pass `expectedUpdatedAt` from a fresh `get_milestone` when updating a milestone.
- Batch independent reads. Use the board for status, filtered `list_milestones` for lists, `search` to find one record.
- Respect the result budget. Page it, do not re-read a whole project to answer a narrow question.
- Keep the record set small and true. Ten honest milestones beat forty noisy ones.

## Never do

- Delete anything. There is no delete tool, and no scope unlocks one.
- Read or write compensation, rates, contact details or email through the agent surface.
- Create an organization, change workspace settings, invite or remove members unless this skill and the person explicitly ask for it.
- Bulk-create a plan without showing it first.
- Edit a file before the `in_development` write returned `executed`.
- Run the verification pass before the milestone is `in_testing`.
- Set `done` without a test report, a passing verification and a recorded acceptance.
- Use scope entries for new scope. Use documents.
- Invent branch names, dates, estimates, URLs or acceptance criteria the person did not provide or approve.
- Put a secret value in a comment, a document or a chat message.
- Claim a client approval, a delivery acceptance or a decision that did not happen.

## Reference files

| File | Read it when |
| --- | --- |
| `references/gates.md` | Before the first write of a session, or when a status transition is in doubt |
| `references/planning.md` | Planning a new project, sizing, sequencing, risks, estimation |
| `references/milestone-design.md` | Writing one milestone, or picking the shape for a work type |
| `references/execution.md` | Starting, building, freezing or hand over a milestone |
| `references/qa.md` | Deciding what to verify and what counts as evidence |
| `references/deployment.md` | Planning a release, going live, rolling back |
| `references/environments.md` | Declaring environments, keys and access requests |
| `references/blockers.md` | Something is stuck, ambiguous or the scope changed |
| `references/checklists.md` | Deciding whether something should be a checkbox |
| `references/records.md` | Writing a brief, spec, report, comment or change request |
| `references/agency-ops.md` | Client cadence, intake, acceptance, onboarding an employee |
| `references/tool-cookbook.md` | Choosing a tool, or checking an argument or a result rule |
