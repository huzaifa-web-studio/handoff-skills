# Agency operations

This is the part that makes the skill behave like a software house rather than a personal task list. It is about who owns what, how often a client hears from you, how a project is kept healthy, and how a person joins a project that an agent started.

Most of it is cadence. A project does not fail because one milestone was hard. It fails because nobody looked at the board for two weeks.

## Roles

| Role | Owns | In Handoff |
| --- | --- | --- |
| Workspace owner or admin | Environments, members, settings | Can create environments and lock scope |
| Project lead | The plan, the client conversation, acceptance | Assigns, decides change requests, answers blockers |
| Deliverer | One milestone at a time | The agent, or an employee driving the agent |
| Reviewer | Verification quality | Reads the report, checks the risky parts |
| Client | The outcome | Sees `shared` documents and accepts |

The agent is a deliverer, and sometimes the reviewer. It is never the project lead and never the client. It does not accept its own work unless the person said so in writing.

## Engagement shapes

The shape decides how much planning is worth doing before code.

| Shape | Planning depth | Milestones | Watch for |
| --- | --- | --- | --- |
| **Discovery sprint** | Brief plus a decision list | 2 to 4 discovery milestones | Producing documents nobody acts on |
| **Fixed scope build** | Full plan, phases, dependencies | 5 to 15 | Scope creep; use change requests without apology |
| **Phased build** | Plan phase 1 in detail, name the rest | 8 to 15 per phase | Plan drift between phases; re-plan at each boundary |
| **Retainer or maintenance** | No long plan; a triage rhythm | Small, one to three at a time | Unbounded intake, no priority owner |
| **Rescue** | Audit first, then a stabilisation plan | Audit, stabilise, then features | Promising dates before the audit |

A rescue is not a build. The first milestone is an audit that produces a review document, and nothing else is promised until it exists.

## Client intake

Before planning, get these or write an assumption for each:

- The business outcome, in the client's words.
- Who uses it, and the one job they must complete.
- Who accepts the work, and how they will check it.
- What exists today: repo, domain, hosting, accounts, data.
- Non-negotiables: stack, brand, compliance, integrations.
- The deadline, and what it is attached to.
- Who on the client side answers questions, and how fast.
- What is explicitly not in this engagement.

The last one is the one people skip, and it is the one that causes the argument in week six.

## Setting up a project

1. `list_projects` with the name. Reuse it if it exists; do not create a near duplicate.
2. `create_project` with a real name, a unique slug, a 300 character description, identity, and any link you actually have.
3. Create the brief as a `requirement`, `shared`.
4. Add the spec only if the size table in `references/planning.md` says so.
5. Create tags for cross-cutting groups only: `frontend`, `backend`, `design`, `content`, `client-review`. Not one tag per milestone.
6. Create the environments the project will really use.
7. Declare the keys you already know about. Note them, do not guess values.
8. Create the milestones, in dependency order, with phases.
9. Present the plan, then confirm.
10. Set `developmentUrl`, `stagingUrl` and `productionUrl` when they exist. Never before.

## Cadence

| Rhythm | Who | What |
| --- | --- | --- |
| Continuous | Deliverer | One milestone at a time, status honest, report at handover |
| Daily | Deliverer | Board reflects reality. No stale `in_development` |
| Weekly | Project lead | Client update, one short comment or message |
| Phase boundary | Lead and client | Demo of the phase, re-plan the next one |
| Release | Lead and deliverer | Runbook, deployment report, release notes |
| Post-release | Lead | Watch window, then review the estimate against tracked time |
| Monthly | Lead | Health review, retainer report |

The weekly update is the cheapest trust mechanism in the business. Five lines, every week, including the weeks when nothing shipped. Template in `references/records.md`.

## Project health review

Ten minutes, once a week, per active project. Read only; no writes unless something is wrong.

1. `get_milestone_board` — is anything sitting in `in_development` for days?
2. `list_milestones` with `due: "overdue"` — anything past its date with no blocked note?
3. `list_change_requests` is per milestone, so use the board's blocked column first, then open the milestone.
4. `get_running_timers` — a timer running overnight is a data error and an estimate problem.
5. `list_documents` — is there a test report for every `ready` milestone?
6. `list_environments` and `list_environment_keys` — keys with no value that a `ready` milestone needs.
7. `list_milestones` with `status: "ready"` — how long has it been waiting, and on whom?
8. The phase: is anything demoable for the client this week?

| Symptom | Likely cause | Action |
| --- | --- | --- |
| Everything `in_development` | No gate, or autonomous building | Re-read `references/gates.md` with the deliverer |
| `ready` with no report | Report treated as optional | Cannot be `ready` without it |
| Milestones much bigger than planned | Sizing by layer, not outcome | Split by outcome at the next boundary |
| Change requests piling up undecided | No decision owner | Name one, set a default |
| Timers running overnight | Handover never finished | Stop, correct with `update_time_entry` |
| Empty environment keys near release | Declared late | Move key declaration into the Definition of Ready |

## Onboarding a person onto a project

An employee picking up an agent-started project needs six things. If any is missing, the project is not handover-ready, whatever the board says.

1. **The brief** — one page, shared, current.
2. **The spec**, if the project has one. Otherwise the brief plus the milestones.
3. **The board**, with phases and the next three milestones named.
4. **The pickup contract** on the milestone they will take: what to read, the branch, the first health check, who to ask, what not to do.
5. **The environment list**, with which keys are set and which are missing.
6. **The commands**: install, dev, test, build, deploy, as the repo actually runs them.

Then, for the first milestone, they should be able to answer: what am I building, how will I know it works, where does it run, and who accepts it. If they cannot, fix the record rather than explaining it in chat, because chat is not where the next person will look.

## Handover between deliverers

When work moves from one agent or person to another:

- The outgoing deliverer leaves the status honest, the timer stopped, and a comment naming where they stopped and what is left.
- The incoming deliverer reads the milestone, the report and the last two comments, then re-runs the health check before writing code.
- A branch mid-flight keeps its name. Do not rename it for tidiness.
- If the estimate is now wrong, say so at handover. A wrong estimate is a planning signal, not a confession.

## Acceptance and sign-off

1. Move to `ready` when verified. Never `done`.
2. Ask for acceptance in the handover comment, naming the two or three things to look at.
3. If a script helps, give numbered steps with expected results, under ten steps.
4. The acceptance is their reply. Quote it in a comment, then set `done` with a `statusNote` naming who accepted and when.
5. Conditions on acceptance are either met now or raised as a change request. `done` on a promise is a lie with a timestamp.

## Maintenance and retainer

When the project is live and the work is ongoing:

- Intake is a triage decision, not a plan. Each request is a defect, a small change, or a new milestone.
- Defects against accepted behaviour: fix, verify, report. No change request.
- Small changes under a threshold the lead sets: one milestone each, batched into a weekly release.
- Anything bigger: change request, then plan.
- One monthly report: what shipped, what is open, what is next, what the tracked time says. Never a rate.

## Capacity

- One active milestone per person, including an agent.
- Two is allowed only when one is blocked and the lead says so, and the board shows both.
- A phase with more parallel work than people is a plan that will slip, and the fix is sequencing, not optimism.
- If a milestone's tracked time exceeds its estimate by more than half, say so at handover and correct the next estimate. Estimates that are never wrong are estimates nobody believes.

## What the agent never does in agency operations

- Quote, negotiate or discuss money, rates or invoices.
- Read or write compensation, contact details or email through the agent surface.
- Contact the client directly about scope, delay or cost. That is the lead's conversation.
- Accept work on the client's behalf, or claim a sign-off that did not happen.
- Create an organization, change workspace settings, invite or remove members unless explicitly asked.
- Promise a date. Give an estimate and let the lead promise.
