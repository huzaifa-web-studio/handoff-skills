# Checklists

A checkbox is a promise that someone will verify something. Used well, it makes a milestone readable at a glance. Used badly, it turns the record into a to-do list that nobody trusts.

The deciding question is always: **will a person tick this, and does the tick mean something?**

## The rule

Checkbox only when all three are true:

1. It is an outcome someone can observe, not a step the agent takes.
2. A person could mark it done or not done without asking a question.
3. The tick is evidence, not intention.

If any is false, it is prose, a table row or a numbered step instead.

## Where checkboxes are live

Handoff parses `- [ ]` lines in a **milestone description** into checklist items with ids. Those are the only boxes `toggle_checklist` can tick.

| Location | Are checkboxes tracked? | Use them for |
| --- | --- | --- |
| Milestone description, `## Acceptance criteria` | Yes, with ids | The 3 to 7 things the person accepts |
| Milestone description, `## Go-live` (release milestones only) | Yes | The deploy sequence that must be walked |
| Project brief or spec document | No. They render, they do not tick | Templates a person copies, never progress |
| Test report | No | Never. Use a table with a Result column |
| Comment | No | Never |
| Status note | No | Never |

A document that looks tickable but is not tracked is worse than prose, because a reader assumes the boxes mean something. In documents, use a table with a `Result` or `Status` column.

The reference files in this skill use plain bullets for the agent's own process checklists, on purpose. A `- [ ]` in this skill means one thing only: a milestone checklist item that a person will tick.

## Choose the format

| The content is | Use | Example |
| --- | --- | --- |
| An outcome the acceptor will verify | Checkbox list | `- [ ] A visitor can submit a booking and see a confirmation` |
| Context, reasoning, a decision | Prose | "Slots are stored as UTC and rendered in the shop's timezone because…" |
| Commands, keys, environment values, comparisons | Table | `| Check | Command | Result |` |
| A sequence a person walks in order | Numbered list | `1. Run the migration 2. Deploy 3. Smoke test` |
| A set of options with consequences | Numbered list, bold lead | `**Option A** — means … and costs …` |
| A list of things in scope, not verifiable one by one | Plain bullets | `- Admin settings, later` |
| A file, path or area to touch | Plain bullets | `- app/booking`, `db/schema` |
| An estimate or a metric | Table | `| Latency p75 | 310 ms |` |

## Writing an acceptance criterion

- **Subject first.** "A visitor can", "The owner sees", "The API rejects", "The migration applies".
- **One observation.** If it needs "and", split it.
- **The failure path when it matters.** "Submitting a taken slot shows a clear message and returns to the picker."
- **Quantify when the quantity is the point.** "within two seconds", "at 375 px and 1440 px", "on the first attempt".
- **No adjectives you cannot test.** fast, clean, robust, secure, user friendly, production ready, scalable.
- **No implementation steps.** "Create the bookings table" is not a criterion; "a booking survives a server restart" is.
- **No self-referential proof.** "Tests pass" is not a criterion unless it names the suite and the command.

## How many

| Count | Verdict |
| --- | --- |
| 1 to 2 | Suspiciously thin. Something is not being checked. |
| 3 to 7 | Right for a milestone. |
| 8 to 10 | Too big, or two milestones wearing one title. |
| More than 10 | Not a milestone. Split it, or move the detail into a table. |

A release milestone may legitimately have an acceptance block plus a go-live block. That is two blocks, not one long one, and the go-live block is a sequence, so it can be checked in order.

## Ticking

- Tick only after the evidence exists. Not when the code is written, not when it "should work".
- Tick with the id from `get_milestone`, and pass `checked: true`. A missing `checked` is a schema error, not a default.
- A tick is progress and survives a lock. It is not a change to the agreement.
- If a criterion cannot be completed as written, do not reinterpret it silently. Either the scope changed (change request) or the criterion is wrong (ask, then update the description).
- A milestone with unticked criteria is `in_testing` or `blocked`. It is never `ready`.
- Do not tick a criterion you verified by reading code only. Reading proves intent, not behaviour.
- If you ticked something and later found it false, untick it and say why in the report. An honest untick is cheap; a false tick costs the client's trust.

## What does not belong in a milestone checklist

| Not a checkbox | Put it here instead |
| --- | --- |
| "Set up the repo", "install dependencies" | Fold into the first milestone that needs it; no criterion |
| "Write tests" | The behaviour's own criterion, plus the report's command table |
| "Deploy to staging" | The `## Go-live` block of a release milestone, or the report's environment line |
| "Definition of Ready" items | A gate, per `references/gates.md`. Never a permanent block |
| "Review the PR" | A comment or the `in_review` status |
| "Ask the client" | A blocked comment |
| "Update the docs" | A criterion only if a person will read the docs: "The endpoint appears in the docs page with a working example" |
| Anything about time or cost | The estimate field, or the release plan |

The Definition of Ready is deliberately excluded: it is a gate the agent runs before starting, not content the client accepts. If a project wants it visible, put it in the brief under a **Working agreement** heading as prose, not as boxes that will never be ticked in order.

## Checklists outside milestones

**The brief.** Do not put boxes in it. A shared document with unticked boxes reads as unfinished work to a client. Use prose and bullets.

**The spec.** Tables for the data model, the interface and the environment matrix. A numbered list for the flow. No boxes.

**The release plan.** A numbered go-live sequence, plus a table of what is verified where. The boxes live in the release milestone, where they can be ticked.

**The test report.** A table:

```markdown
| Criterion | Check | Result |
| --- | --- | --- |
| A visitor can book a slot | manual, mobile width, staging | pass |
| Taken slot is rejected | automated, `bun test booking` | pass |
| Owner receives one email | manual, inbox checked | pass |
```

**The handover comment.** Never boxes. Three lines and a link.

## Anti-patterns

- A milestone with a checklist that restates the acceptance criteria in different words, so both look half done.
- Ticking everything at the end in one pass, which makes the ticks a formality rather than a record.
- A checklist item that no tool or person can verify: "the code is maintainable".
- Boxes in a shared brief, which make a finished project look unfinished.
- Reusing the acceptance block as a task list while building. It is not a task list; it is the thing you are proving.
- Adding a box mid-build because it was forgotten. If it is real scope, it needs a change request first.
