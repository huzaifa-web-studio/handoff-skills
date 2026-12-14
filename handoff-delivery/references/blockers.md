# Blockers, decisions and drift

A blocker is the moment a delivery record either becomes honest or starts lying. Handled well, it is one status, one comment and a decision. Handled badly, it becomes a week of the agent guessing and the person discovering it later.

The rule: **when you cannot proceed without a human, say so immediately, name the exact question, and stop building that milestone.**

## Blocked, stuck or waiting

These are not the same, and using the wrong one makes the board unreadable.

| Situation | Status | Why |
| --- | --- | --- |
| Needs a decision, access or an external change | `blocked` | A human must act |
| A test fails and you are fixing it | `in_testing` or `in_development` | Normal work, not a blocker |
| A reviewer or client has it | `ready` or `in_review` | Waiting on acceptance, not blocked |
| The person asked you to pause | `in_development` with a note, or `blocked` if it will not resume this phase | Paused is not blocked; say which |
| The complexity is higher than expected | `blocked` only if it changes scope, otherwise keep working | Hard is not blocked |

Never use `blocked` to mean "I am not finished". Never use `in_development` to mean "I am waiting".

## The categories

Name the category in the comment. It decides who acts and how fast.

| Category | Looks like | Who resolves |
| --- | --- | --- |
| **Decision** | Two valid options with different consequences | The person or the client |
| **Ambiguity** | The requirement can be read two ways | The person |
| **Access** | Repo, environment, account, permission, key value | The person or an admin |
| **Dependency** | Another milestone or an external team must land first | The owner of that work |
| **Provider** | A third party is down, rejected the account, or behaves differently from the docs | The person, usually with the provider |
| **Technical impossibility** | The criterion cannot be met as written | The person, with options |
| **Client input** | Content, design, copy, approval, credentials | The client, through the person |
| **Scope** | The work is real but not in the agreement | The person, via change request |

A blocker with no category is usually ambiguity that the agent has not yet articulated.

## The protocol

1. **Stop building that milestone.** Do not keep a background branch going and call it a proposal.
2. **`update_milestone`** with `status: "blocked"` and a `statusNote` under 500 characters. The API requires one.
3. **One comment** with the question, the options and the consequences.
4. **A change request** if the answer changes scope. Nothing else.
5. **`stop_timer`.** A timer running while blocked fabricates the estimate.
6. **Say what you will do next**: wait, or work on a named independent milestone if the person allows it.

The `statusNote` is the one line on the card. The comment is the reasoning. Do not put the reasoning in the note, and do not leave the note empty.

### Status note

```
Needs the payment provider chosen before checkout can start.
```

```
Staging has no DATABASE_URL; booked at 14:20, owner notified.
```

```
Client has not sent the logo set; content milestone cannot start.
```

Not: "waiting", "in progress", "blocked on stuff".

### Comment

```markdown
Decision needed: which payment provider for checkout?

1. **Stripe** — global cards, deposits and refunds work out of the box, 2.9% + 30c per charge, needs a business account approval.
2. **Paddle** — acts as merchant of record, handles tax, higher fee, slower payout, less control over the checkout UI.
3. **Manual invoice** — no integration now, no card payments in v1.

I am holding milestone 2 at blocked. My default if I hear nothing by Thursday is option 1, which keeps the release date and adds about a day.
```

What makes it work:

- The question is in the first line.
- Each option has a consequence, not just a name.
- The default is stated, so silence does not stall the project.
- The cost or trade-off is in the person's terms, never a rate you invented.

What not to write: three paragraphs of context before the question, a stack of options with no recommendation, or a request for "thoughts".

## Drift

Drift is new work appearing that is not in the accepted scope. It is the main reason delivery records stop being true, because the path of least resistance is to absorb it quietly.

### Is it drift?

| The request | Is it drift? | Do |
| --- | --- | --- |
| "Make the button blue" during the milestone that builds the button | No, it is the milestone | Do it |
| "This crashes when I double click" | No, a defect against a criterion | Fix it, note it |
| "Also add deposits" during the booking milestone | Yes | Change request |
| "Can we also do the owner's mobile app" | Yes, and it is a new project | Change request or a new project |
| "Use Postgres instead of D1" | Yes, architecture | Change request, and probably a discovery milestone |
| "The client wants the logo bigger" on a finished milestone | Yes, if it reopens accepted work | Change request, or a small new milestone |

The test: does accepting it change what someone already agreed to? If yes, it is drift.

### The change request

`create_change_request` with `projectId`, `milestoneId`, `title` and `markdown`. Template in `references/records.md`.

It must contain:

- **What changed**, in plain language a client can read.
- **Why** — the trigger: client request, technical constraint, or a bug in the original plan.
- **Impact** — time on this milestone, what moves elsewhere, and any new cost or dependency.
- **Proposed approach** — one or two sentences, and what happens to the current milestone.
- **If declined** — what is delivered instead, so the decision is informed.

Then wait. `decide_change_request` is the person's or the client's call, not the agent's. Do not build the change, and do not build a "prototype" of it, while it is open.

### After the decision

| Decision | Do |
| --- | --- |
| Accepted | Update the milestone description, note the change under Technical notes, re-check the estimate and dependencies, then build |
| Declined | Note it, deliver what was agreed, and keep the alternative in the record |
| Withdrawn | Close it out, no other action |

If the decision arrives as a new instruction in chat, it still needs to be recorded. A decision that exists only in chat is not a decision a reviewer can find.

## Escalation

| Level | Who | When |
| --- | --- | --- |
| 1 | The agent's comment on the milestone | Immediately, for anything blocking |
| 2 | The person driving the session | Same turn, in chat, with the same question |
| 3 | The project lead or workspace admin | When the person cannot decide, or it is a scope or contract question |
| 4 | The client | **Through the person**, never by the agent. Only when the person asks for it |

The agent does not message a client directly about scope, money or delay. That is the person's conversation. The agent's job is to make the question sharp enough that the person can have it in one message.

## Waiting without idling

Blocked on milestone A does not mean the session is over.

Allowed while blocked:

- Read-only work that sharpens the question: check the provider's current docs, profile the data, reproduce the failure.
- Preparing the change request or the decision options.
- Working on a **named independent** milestone, if the person says yes. Then say clearly that A is blocked and B is in progress.
- Writing the report for what was already verified.

Not allowed:

- Building a guess at the answer.
- Starting the next milestone just to stay busy, in `single` or `checkpoint` contract.
- Leaving the blocked milestone in `in_development`.
- Leaving the timer running.

## Unblocking

When the answer arrives:

1. `get_milestone` again. The record may have changed while you waited.
2. Record the decision in a comment, with who decided and when. One line.
3. Move the status back to where the work actually is: `in_development` if it was mid-build, `todo` if it never started.
4. Restart the timer, and continue from the matching gate.
5. If the decision changed scope, the change request must be closed first.

Never move `blocked` straight to `ready`. Nothing was verified while it was blocked.

## Blocker hygiene

- One open blocker per milestone. If a second appears, either it is the same root cause (update the comment) or the milestone should be split.
- Update the note when the situation changes; do not stack comments that contradict each other.
- When a blocker clears, say so in a comment. A resolved blocker that nobody recorded looks like a milestone that was never stuck.
- If a blocker has been open longer than the milestone's estimate, that is a planning signal: say it to the person.
- Never close a blocker by reinterpreting the criterion. That is a scope change wearing a disguise.

## Anti-patterns

- Asking a question in `in_development` and continuing to build around it.
- "Let me know if this is wrong" while shipping the guess.
- A status note that says "blocked" and nothing else.
- Five comments about one blocker, each a partial question.
- Raising a change request for a bug fix, which trains the person to ignore change requests.
- Absorbing a client request mid-build because it was easier than asking.
- Waiting silently. If you are waiting, the board must say so.
