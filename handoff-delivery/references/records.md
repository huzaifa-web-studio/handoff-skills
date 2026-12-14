# Records

A record is read by a person who was not there. Write for that person. Short sentences, outcome first, no filler, no praise, no restating the diff.

These templates are deliberately plain. Consistency is what makes a project skimmable after fifty records.

Two rules that apply to all of them:

- **One document, one purpose.** A brief that also contains a test report will be out of date in a week.
- **No checkboxes outside a milestone description.** They are not tracked, and they make finished work look unfinished. Use a table with a `Result` column.

## Project brief

`create_document`, `kind: requirement`, `visibility: shared` unless the work is internal. Title: `Project brief: <project name>`.

```markdown
# Project brief: <name>

## Goal
One paragraph. What exists at the end that does not exist now.

## Definition of done
Three sentences maximum. Someone should be able to decide "done" from this.

## Who uses it
The people and roles, including the client. Note who accepts the work.

## Must have
- Three to six outcomes, no implementation detail.

## Later
- What is deliberately in a later phase, so it is not mistaken for missing.

## Constraints
Stack, integrations, existing code, budget shape, deadline, hosting, data rules.

## Out of scope
The things a reader might assume are included but are not.

## Assumptions
What you assumed to keep planning. Each one a person can correct.

## Open questions
Each question with the default you will take if nobody answers.
```

Keep it under a page. The **Out of scope** section is the one a client reads before asking for something, so make it specific.

## Spec and architecture

Medium and large projects only. `kind: requirement` when it is the agreement, `note` when it is working detail. Title: `Spec: <project name>`.

```markdown
# Spec: <name>

## 1. Context
What exists, what this changes, and the constraint that shapes it.

## 2. Users and roles
| Role | Can | Cannot |
| --- | --- | --- |

## 3. Core flows
Numbered, per flow, at the level of "who does what and what changes".

## 4. Data model
| Entity | Key fields | Relationships | Notes |
| --- | --- | --- | --- |

## 5. Interfaces
| Surface | Shape | Auth | Notes |
| --- | --- | --- | --- |

## 6. Auth and permissions
Who signs in, how sessions work, what a wrong user is prevented from doing.

## 7. Integrations
| Service | Purpose | Failure behaviour | Keys |
| --- | --- | --- | --- |

## 8. Environments
| Key | Development | Staging | Production | Restricted |
| --- | --- | --- | --- | --- |

## 9. Non-functional
Performance target, accessibility level, browser support, data retention, backup.

## 10. Decisions
Link each decision record, or one line each: decision, reason, cost.

## 11. Open questions
Each with the default you will take.
```

The data model and the environment matrix are the two sections that save the most time later. Do not skip them because the project "feels simple".

## Decision record

One short document per decision that would be expensive to reverse. `kind: note`, `visibility: internal` unless the client agreed to it and should see it. Title: `Decision: <the choice>`.

```markdown
# Decision: <the choice>

Date: 3 Nov 2026 · Decided by: <person> · Status: accepted

## Context
The situation that forced a choice, in three sentences.

## Options
1. **<A>** — what it gives, what it costs.
2. **<B>** — what it gives, what it costs.

## Decision
Which one, and the one sentence reason.

## Consequences
What becomes easy, what becomes hard, what would make us revisit it.
```

Use it for: the data model, tenancy, auth strategy, money handling, the queue or job runner, the hosting platform, a vendor choice. Not for code style.

## Milestone description

The template, the criteria rules, the agent execution contract and the human pickup contract are in `references/milestone-design.md`. Do not duplicate the milestone body into a document; the description is the requirement.

## Test report

`create_document`, `kind: test`, linked with `milestoneId`. `visibility: shared` when the client should see proof, `internal` otherwise. Title: `Test report: <milestone title>`.

```markdown
# Test report: <milestone title>

Milestone: <reference> <title>
Date: 3 Nov 2026
Environment: <branch, commit, host or container, database>

## What was tested
The criteria in scope, quoted from the milestone, and how each was checked.

| Criterion | Check | Result |
| --- | --- | --- |
| A visitor can book a slot | manual, mobile width, staging | pass |
| A taken slot is rejected | automated, `bun test booking` | pass |

## Commands and results
| Check | Command | Result |
| --- | --- | --- |
| Typecheck | `bunx tsc --noEmit` | pass |
| Lint | `bun run check` | pass, 0 errors |
| Unit | `bun test` | 42 pass, 0 fail |
| Build | `bun run build` | pass |

## Behaviour verified
- The action performed and the observed result, one line each.
- Include the failure path you actually saw, not the one you expected.

## Not covered
- What was not tested, why, and the risk that leaves.

## Risks
- What could break in production, and what to watch after deploy.

## Review hints
- Two or three specific things the reviewer should look at first.
```

Never write "all tests pass" alone. A reviewer cannot tell what ran.

## Deployment report

`create_document`, `kind: test`, linked to the release milestone. `visibility: shared` when the client wants release proof, `internal` otherwise. Title: `Deployment report: <version>`.

```markdown
# Deployment report: v1

Date: 14 Dec 2026, 15:10 PKT
Commit: <sha> · Version: v1 · Environment: Production
Run by: <person or agent> · Watcher: <person>, first 60 minutes

## What was deployed
- The change in one or two sentences, in product language.
- Milestones included: <references>.

## Migration
| Step | Command or path | Duration | Result |
| --- | --- | --- | --- |

## Smoke set
| # | Check | Expected | Result |
| --- | --- | --- | --- |
| 1 | `GET /health` | 200 ok | pass |

## Verified
- What was checked in production, with the observation.

## Not verified
- What could not be checked, and the risk.

## Rollback
- Trigger, method, and whether it was exercised.

## Watch
- What to look at in the first hour, and what would make us roll back.
```

## Handover comment

One comment per milestone at handover. `create_comment`. Three lines plus a link.

```
Shipped: <what a user can now do>.
Verified: <the checks> and <the behaviour>. Report: <document title or link>.
Look at: <one or two specific things>.
```

For a release, add a fourth line: `Live at: <url>. Watch: <what to watch>.`

## Decision comment

One comment when a decision is made, so the reasoning survives.

```
Decision: <what was decided> by <person> on <date>.
Why: <the reason, not the whole history>.
Affects: <milestone or scope>.
```

## Blocked comment

One comment, the question first, then options with consequences, then the default.

```markdown
Decision needed: <the exact question>.

1. **<Option A>** — means <consequence> and <cost>.
2. **<Option B>** — means <consequence> and <cost>.

I am holding <milestone> at blocked until this is answered.
My default if I hear nothing by <day> is <option>, which <effect>.
```

## Environment request

One comment, all keys in one place.

```markdown
**Keys needed now:** `KEY_ONE`, `KEY_TWO` on <environment>

- Why: <what cannot work without them>.
- Where to get them: <dashboard path or command>.
- Format: <prefix or shape>, so a wrong paste is obvious.
- Owner: @[Name](user:<id>)
- Blocked without it: <milestones>.

Declared in Handoff. Please set the value in the app, not here.
```

## Change request

`create_change_request` with `title` and `markdown`. This is a formal ask, so it is client readable.

```markdown
## What changed
The new or changed requirement, in plain language.

## Why
The trigger: client request, technical constraint, or a bug in the original plan.

## Impact
- Time: <estimate delta on this milestone>
- Other milestones: <what moves, or "none">
- Cost or dependency: <anything new, or "none">

## Proposed approach
One or two sentences, and what happens to the current milestone.

## If declined
What is delivered instead, so the decision can be made with the alternative in view.
```

Do not continue the affected work until `decide_change_request` returns a decision.

## Review document

For findings from an external review, an audit, or a QA pass with more than a couple of items. `kind: review`. Title: `Review: <what was reviewed>`.

```markdown
# Review: <scope>

Date · Reviewer · What was reviewed (branch, URL, version)

## Summary
Two sentences: what is sound, and the one thing that matters most.

## Findings
| # | Severity | Finding | Evidence | Suggested action |
| --- | --- | --- | --- | --- |
| 1 | Major | <the behaviour that is wrong> | <how it was observed> | <fix or decision> |

## Not reviewed
What was out of scope for this review.

## Recommendation
Ship, ship with conditions, or hold, with the reason.
```

Severity in plain words: blocker, major, minor, note. Every finding has evidence, or it is an opinion.

## Post-incident note

After a production problem is stabilised. `kind: note`, `internal`. Title: `Incident: <what broke>, <date>`.

```markdown
# Incident: <what broke>

Detected: 14 Dec 2026, 16:02 PKT · Resolved: 16:31 · Impact: <who and what>

## Timeline
| Time | Event |
| --- | --- |

## Cause
The mechanism, not the blame.

## Fix
What was done to restore service, and what was done afterwards.

## Prevention
- One change that makes a repeat less likely, with an owner.

## Follow-up
- Milestone or change request that carries the prevention work.
```

Blameless and specific. "The deploy skipped the migration because the runbook step was after the deploy step" beats "human error".

## Weekly client update

One comment or message per week while a project is active. Short enough to read on a phone.

```markdown
**Week of 8 Dec**

Shipped: owner dashboard, booking list with filters.
Next: email confirmation and reminders.
Waiting on: the Resend key on Staging (declared, not set).
Decisions: none this week.
Links: <release note or report>
```

If there is nothing to report, say so in two lines. Silence reads as a problem.

## Status notes

`statusNote` is a 500 character field shown on the milestone. Use it for the one thing a reader needs to know now.

- Blocked: "Needs the payment provider choice before checkout work can start."
- Ready: "Verified on the staging deploy at 14:20, report linked."
- Cancelled: "Dropped after the client moved booking to Q2."

No status notes that repeat the title or say "in progress".

## Comment rules

A comment exists for what the diff cannot say.

Use one when:

- A decision was made and the reason is not obvious from the code.
- Work is blocked and a person must answer.
- A milestone is handed over.
- Something in production changed a person's expectation.

Do not use a comment to:

- Narrate file changes, commits or tool calls.
- Repeat the test report.
- Ask for praise or confirm understanding.
- Announce that work started. The status says that.

Mentions are written `@[Display Name](user:<id>)` using ids from `list_members`. Environment keys are written `$KEY` and only resolve if the person can read that environment.

## Documents

| Kind | Use for | Visible to |
| --- | --- | --- |
| `requirement` | The brief, a spec, a client agreement | `shared` usually |
| `test` | A verification or deployment report | `shared` for client proof, else `internal` |
| `review` | A review or audit of delivered work | `shared` when the client reviews |
| `note` | Decisions, incidents, working notes, release notes | `internal` unless the client should read it |
| `reference` | Runbooks, environment matrices, handbooks | `internal` usually |
| `change` | Legacy change documents, prefer change requests | as needed |

Rules:

- Link with `milestoneId` so the milestone shows its evidence.
- Use `isPrimary` only when a shared requirement truly replaces the milestone requirement.
- Do not create a document to say something a comment can say.
- Update with `expectedUpdatedAt` so a human edit is not overwritten.

## Dates, numbers and units

- Dates always as `3 Nov 2026`. Times with a timezone when they cross a day or an incident.
- Estimates in minutes in the API, shown as hours and minutes to a person.
- Counts exact, never "several". "42 pass, 0 fail" not "tests pass".
- Percentages with the base: "3 of 27 bookings", not "11%".
- Never invent a number, a date or a URL. An estimate is a guess you are willing to defend, not a target.
