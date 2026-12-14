# Milestone design

A milestone is a unit of agreement, not a unit of work. It says what will be true when it is finished, how that will be proven, and what a person can do with it. Everything else in the record exists to make those three things checkable.

This file is the anatomy, then the shapes to use for common work, then the two contracts that make a milestone executable: one for the agent, one for the human who picks it up.

## Anatomy

A milestone has five parts, in this order, in the description.

```markdown
## Why this exists
One paragraph. What this unblocks, for whom. Not a restatement of the title.

## Outcome
The user-visible result, one or two sentences, stated as something that is now true.

## Acceptance criteria
- [ ] Observable outcome one.
- [ ] Observable outcome two.
- [ ] Observable outcome three.

## Technical notes
Only what a new engineer cannot infer: the data shape, the integration, the
decision already made and why, the file or area to touch.

## Dependencies
- What must land first, or "None".
```

Then the fields that are not in the body:

| Field | What it carries | Rule |
| --- | --- | --- |
| `title` | The outcome, in outcome language | "Visitor can book a slot", not "booking module" |
| `phaseNumber` | The release slice | 1 to 4 in most projects |
| `version` | The release label | Only when the project ships in named releases |
| `estimateMinutes` | Honest verification-weighted estimate | See `references/planning.md` |
| `assigneeUserIds` | Who owns it | Use `suggest_assignees` when unsure |
| `dueDate` | When it is needed | Only when a date was agreed |
| `tagIds` | Cross-cutting groups | Only for a group that repeats |
| `branchName` | The link between record and code | Leave the default; set it once if empty |

## The acceptance criteria are the milestone

Everything else can be rewritten without changing the agreement. The criteria cannot, because they are what the person accepted.

Rules:

- One observation, one box. If it needs "and", it is two boxes.
- Start with the subject: "A visitor can", "The owner sees", "The API rejects".
- Include the failure path when it matters: "An overlapping booking is rejected with a clear message."
- No adjectives that cannot be tested: fast, clean, robust, user friendly, production ready.
- Three to seven boxes. More than seven means the milestone is too big.
- Every criterion must be falsifiable. If no observation could make it fail, delete it.

| Bad | Why | Good |
| --- | --- | --- |
| Build the booking system | A step, not an outcome | A visitor can pick a slot and submit a booking |
| Code is clean | Untestable | The project's lint and typecheck commands exit zero |
| Fast | Unmeasurable | The booking page responds within 500 ms at the 75th percentile on a warm staging deploy |
| Handles errors | Too broad | Submitting a slot that was just taken shows "that slot was taken" and returns to the picker |
| Tests written | A step | The booking overlap rule is covered by a test that fails when the rule is removed |

## The two contracts

A milestone written for an agent to execute needs the first. A milestone written for an employee to pick up needs both.

### Agent execution contract

Add to **Technical notes**:

```markdown
### Execution
- Repo: <url> · Branch: <branchName or "default derived">
- Area: <the directories or files this should touch>
- Stack: <language, framework, package manager, database>
- Commands: <lint / typecheck / test / build, exactly as the repo runs them>
- Environment: <local only, or which environment has the dependencies>
- Keys needed: <names only, values live in the environment>
- Done means: <the proof, in one line>
```

Why this matters: without it the agent guesses the package manager, invents a test command, and writes a report nobody can reproduce. With it, a second agent can pick the milestone up cold.

### Human pickup contract

Add to **Technical notes**, and only when a human will actually do it:

```markdown
### Picking this up
- Read: <the brief section, the spec section, or "the milestone above is enough">
- Start: <the branch, the command, the URL>
- First check: <one thing that tells you the environment is healthy>
- Ask: <person or channel> about <the specific ambiguity>
- Do not: <the thing that looks tempting and is out of scope>
```

A milestone without a pickup contract is not ready for a person, only for the agent that already has the context in its window.

## Shapes by work type

These are the shapes that repeat. Copy the skeleton, replace the nouns.

### A public page or flow

Outcome: a visitor can do the thing without an account.

Criteria:

- The page renders on a fresh browser with no console errors.
- The primary action completes and the result is visible without a refresh.
- The empty state and the error state both render something a person understands.
- The layout holds at 375 px and 1440 px.
- The action works with JavaScript's slow path: double submit does not duplicate.

### An authenticated area

Outcome: a signed-in user can do the thing, and someone who is not signed in cannot.

Criteria:

- Sign in works with a valid account and fails with a clear message on a wrong password.
- A protected route redirects to sign in and returns to the requested page after.
- The session survives a refresh and expires correctly.
- A second user cannot read the first user's data by changing an id in the URL.
- Sign out clears the session and the back button does not restore the page.

### An API or service change

Outcome: a caller can do the thing, and a bad caller gets a usable error.

Criteria:

- The happy path returns the documented shape, with a real request shown in the report.
- Each error path returns the documented status and body.
- Invalid input is rejected before it reaches the database.
- The endpoint is idempotent where the client may retry.
- The OpenAPI or equivalent contract is updated, or the docs page is.

### A data change or migration

Outcome: the new shape is live and the old data is readable in it.

Criteria:

- The migration applies cleanly on a copy of production-shaped data.
- A read proves the new shape, with a query and its output in the report.
- The backfill handles the known dirty cases, named explicitly.
- The write path still works during and after the migration.
- The rollback path is described, and either exercised or marked untested with the reason.

### An integration

Outcome: the two systems exchange the thing, and one failing does not break the other.

Criteria:

- A real request crosses the boundary, shown with a request id or log line.
- The provider's error response is handled and surfaced, not swallowed.
- A timeout produces a defined behaviour rather than a hung request.
- Retries are bounded and do not duplicate side effects.
- The credentials come from the environment, never from the code.

### Infrastructure or deployment

Outcome: the environment exists and the app runs in it.

Criteria:

- The app boots from a clean environment with only the declared keys.
- The health check returns healthy.
- The deploy is repeatable: a second run from the same commit produces the same result.
- A failed deploy leaves the previous version serving.
- The runbook a person would follow is written and linked.

### An AI or model-backed feature

Outcome: a fixed set of inputs produces behaviour inside the agreed bounds.

Criteria:

- An evaluation set exists, with the inputs and the expected behaviour, in the repo.
- The evaluation runs with one command and reports a score, not a vibe.
- Every guardrail has a test: refusal, empty input, oversized input, adversarial input.
- The failure path is defined when the model is slow, rate limited or unavailable.
- Cost and latency per call are measured and recorded.

### A content or design milestone

Outcome: the content is live and correct, and the source of truth is named.

Criteria:

- Every page in scope renders the approved copy, with a link to it in the report.
- No broken links, no placeholder text, no lorem ipsum.
- Images have alt text and are compressed.
- The source of truth for future edits is documented.
- The layout holds at mobile and desktop widths.

## Splitting and merging

Split when:

- The criteria need more than seven boxes.
- Two different people would verify different halves.
- The milestone needs more than about two agent sessions.
- One part can ship and be useful without the other.

Merge when:

- Neither can be demonstrated without the other.
- They always ship together.
- Splitting produces a milestone whose only criterion is "the other one works".

Never split to look busy. Forty milestones for a five-milestone project is a failure of nerve, and it makes the board unreadable.

## Versioning a milestone that changed

When the agreed scope changes, do not quietly rewrite the description:

1. Raise a change request with the delta and the impact.
2. When it is accepted, update the description and add a line under **Technical notes**: `Revision: scope changed on <date> per change request <title>.`
3. Re-check the estimates and the dependencies that moved.

A description edited without a change request is the single most common way a delivery record stops being true.

## A filled example

```markdown
## Why this exists
The booking site cannot take a booking until a visitor can see real availability.
Everything after this milestone depends on a booking existing.

## Outcome
A visitor on the public page picks a free slot, submits their name and phone,
and sees a confirmation. The owner receives the booking in their inbox.

## Acceptance criteria
- [ ] A visitor on a phone can pick a free slot, submit, and see a confirmation within two seconds.
- [ ] A slot already taken is shown as unavailable before the visitor can pick it.
- [ ] Submitting a slot that was taken in the meantime shows a clear message and returns to the picker.
- [ ] The owner receives one email per booking with the time, name and phone.
- [ ] The booking survives a server restart.

## Technical notes
### Execution
- Repo: github.com/<org>/<repo> · Branch: default derived from reference
- Area: `app/booking`, `db/schema`
- Stack: Next.js on Workers, D1, Resend for email
- Commands: `bun run check`, `bunx tsc --noEmit`, `bun test`, `bun run build`
- Keys needed: `RESEND_API_KEY` on Development (declared, not set)
- Done means: a real booking on the staging URL, with the email received

### Decisions
Slots are stored as UTC instants and rendered in the shop's timezone. Chosen
because the shop may later open a second location in another timezone.

## Dependencies
- None. This is the first milestone after the public page.
```
