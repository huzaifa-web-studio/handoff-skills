# Execution

Execution is a loop with a visible end: pick one milestone, admit it, build it, freeze it, prove it, record it, hand it over. The loop exists so a person can follow a week of agent work by reading five small records instead of a diff dump.

The gates are in `references/gates.md`. This file is what happens between them.

## Before the first write

1. `get_agent_context`. Note the approval mode per group and whether `usage.writeBlocked` is true. If it is, this is a read-only session and you say so.
2. `get_milestone_board`. Pick one milestone and name it in your reply, with its phase.
3. Declare the run contract in one line: `Run contract: single`, `checkpoint` or `continuous`.
4. `get_milestone` once. Keep the checklist ids, `branchName`, `updatedAt`, lock state, linked documents and any open change request.
5. Run the Definition of Ready. Fail one, stop.

Do not read the whole board's card details to plan your week. The board is for choosing; the milestone is for building.

## Starting

`update_milestone` with `status: "in_development"`, a unique `clientNonce`, and a `statusNote` only if it adds something the board does not already say.

Then check the result:

| Result | What it means | What you do |
| --- | --- | --- |
| `executed` | It is live | Proceed to the branch |
| `approval_required`, `pending` | Queued for a person | Stop. Say which approval is waiting. Do not touch a file. |
| `stale` | Someone edited it | Re-read once, re-check the criteria, retry |
| `throttled` | Budget or rate | Wait `retryAfterMs`, do reads, never another write |

Only `executed` unlocks the editor.

## Branch

Check out the milestone's `branchName`. It is the link between the record and the code, so it is not a place for creativity.

```
git checkout <branchName>        # exists from a previous attempt
git checkout -b <branchName>     # first time
```

If `branchName` is empty, derive it once from the reference and write it with `update_milestone` before creating it. If the repository has a different convention, use the milestone branch anyway and note the mismatch in the handover. A person searching for the branch of `HND-4KQ7M` must find the code.

Never reuse a branch from an unrelated milestone, and never build on the default branch for a milestone that has its own.

## Time

`start_timer` on the milestone when the branch is checked out. The response carries the timer session; keep its `sessionId` for `stop_timer`.

- `heartbeat_timers` with the entry ids every 30 to 60 seconds while a long run is active. The sweeper stops a silent timer after five minutes, and a stopped timer under-reports the work.
- `stop_timer` at handover, with the `sessionId`.
- `log_time` only for work already finished, with a start and end instant.
- Correct a wrong entry with `update_time_entry`. There is no delete.
- Never leave a timer running overnight or while waiting for an answer. A timer that runs while blocked destroys the estimate view.

If the workspace does not track time, skip this section and say nothing about it.

## Build

Before coding, write a three to five line plan in your reply: the files or areas, the order, and what you will run to prove it. That plan is for you; it does not go into Handoff.

While building:

- **One reason per commit.** If the message needs "and", split the commit.
- **Tests with the behaviour**, not in a later commit.
- **No secrets, no debug logging, no commented-out blocks, no generated bundles, no local environment files.**
- **No formatting-only commit mixed with logic**, unless the repo has no formatter.
- **No unrelated refactor.** If you want to fix something adjacent, write it down and raise it later.
- **Read before you overwrite.** If a file has work you did not write, understand it first.
- **Match the surrounding style.** The correct pattern is the one already in the repo.

Commit messages a person can read:

```
feat(booking): add slot availability query and endpoint
test(booking): cover overlapping booking rejection
fix(booking): keep the timezone when a slot crosses midnight
```

### When the milestone turns out to be bigger

Stop at the first sign that the record is wrong, not after building it.

| Discovery | Do |
| --- | --- |
| The milestone is two milestones | Finish the smallest coherent half, hand it over, raise the split as a change request for the rest |
| A criterion cannot be met as written | Blocked. Ask. Do not quietly reinterpret it |
| A new dependency or paid service is needed | Change request, then blocked |
| The data model is wrong | Stop. That is an architecture decision, not a build step |
| Existing code contradicts the plan | Note it, adjust within scope if safe, otherwise block |
| You need a key nobody has | Declare it, block, comment |

A milestone that grows silently is the main reason delivery records stop matching reality.

## Freeze

When the feature is complete and you believe it works, move to `in_testing` **before** the verification pass.

`in_testing` means: the code is frozen, and verification is now the work. It does not mean "I ran one test". It means nothing else will be written until the pass is done, except fixes for what the pass finds.

Then verify. Full authority on what that means: `references/qa.md`.

A defect found during verification sends you back to building. That is normal, and it does not need a status change if you are still inside the same testing window: fix, commit, re-run. If it sends you back for a substantial rework, say so in the report.

## Prove it

The report is the deliverable a reviewer reads instead of re-running everything. Create it with `create_document`:

- `kind: "test"`
- `visibility: "shared"` when the client should see the evidence, `internal` for staff only
- `milestoneId` set, so the milestone shows its evidence
- Title: `Test report: <milestone title>`

Template and evidence standard: `references/records.md` and `references/qa.md`.

A report that says "all tests pass" proves nothing. A report that lists the command, the count and one behaviour you actually saw is evidence.

## Tick

`toggle_checklist` with the item id from `get_milestone` and `checked: true`. One call per item, only after the observation.

- Tick after the verification, never before.
- If an item cannot be completed as written, do not reinterpret it silently. Either the scope changed (change request) or the item is wrong (ask, then update the description).
- A tick survives a milestone lock, because it is progress against the agreement, not a change to it.
- Leave no unexplained unticked item. If something is unticked, the status is `in_testing` or `blocked`, never `ready`.

## Hand over

Sequence for a normal finish:

1. Feature complete: `in_development` to `in_testing`.
2. Verification and report.
3. All criteria pass: `in_testing` to `ready`, with `expectedUpdatedAt`.
4. One comment with the handover.
5. If repository files changed, `record_milestone_file_changes` for this milestone before the final reply: append plain-language reason groups, no code/function names/line numbers. Skip if no files changed.
6. `stop_timer`.

`expectedUpdatedAt` must be current. Every successful write returns a new `updatedAt`; carry it forward. If a write's result does not include one, `get_milestone` once before the next status write. Using the value from the start of the session is how you get `stale` for no reason.

Handover comment, three lines plus a link:

```
Shipped: slot availability, booking submit, owner notification.
Verified: typecheck, 14 unit tests, manual booking on mobile width. Report: <link>.
Look at: the timezone handling when a slot crosses midnight, and the empty state.
```

What not to write: a changelog of every file, an apology, praise for the code, or a claim that the client approved anything.

## Then what

The run contract decides.

| Contract | After `stop_timer` |
| --- | --- |
| `single` | Report the handover in chat and stop. The next milestone needs a yes. |
| `checkpoint` | Same, and say the assumption: "I stopped after one. Say continue to chain them." |
| `continuous` | `get_milestone_board` again, pick the next `todo` in the same phase, announce it in one line, re-enter at the read. If the phase is finished, stop and report. |

In continuous mode, still run every gate. The gates are what make the chain trustworthy; skipping them turns a fast session into an unverifiable one.

Continuous stops itself on the first of:

- A Definition of Ready failure on the next milestone.
- A `blocked` status.
- An open change request.
- The same verification failing twice.
- A missing environment value.
- The phase boundary, unless the person said whole project.
- A new instruction from the person.

Say which trigger stopped it. Do not blame the tool.

## Resuming and reopening

| Situation | What to do |
| --- | --- |
| Same milestone, next day | `get_milestone`, confirm status, continue from the matching gate. Do not rewrite the description |
| A reviewer found a failed criterion | `ready` to `in_development` is allowed for a defect. Post a comment naming the criterion that failed, fix it, re-verify, back to `ready` |
| The client wants something new | Not a reopen. Change request first, then `in_development` if accepted |
| Parked by the person | Leave `in_development` with a `statusNote` naming who parked it and where the branch stopped. If it will not resume this phase, `blocked` with the reason |
| A dependency is still open | Do not start. Move to `blocked` with the dependency named, or pick an independent milestone instead |

## Anti-patterns

- Reading every milestone card, then building the whole plan in one pass.
- Editing code before the `in_development` write returned `executed`.
- Running the tests first and moving to `in_testing` afterwards to match.
- One enormous commit that lands the milestone.
- A comment per commit, so the discussion becomes a second diff.
- Ticking because the code compiles.
- A report with no command and no observation.
- Marking `done` because the agent ran out of tasks.
- Absorbing a client request mid-build.
- Leaving the timer running while waiting for an answer.
- Re-reading the milestone before every write "to be safe", then building from the wrong `updatedAt`.

## Worked session, single

Input: "Start on the booking milestone."

1. `get_agent_context`. Write access confirmed.
2. `get_milestone_board`. Choose `Visitor can book a slot`. Declare `Run contract: single`.
3. `get_milestone`. Read criteria, keep ids, `branchName`, `updatedAt`.
4. Definition of Ready: all eight pass except `RESEND_API_KEY` has no value. Declare it, post a comment, set `blocked`, stop. **This is a correct session.** The milestone is not ready and the agent did not build.
5. Next day the value is set. `get_milestone` again.
6. `update_milestone` to `in_development`. `executed`.
7. `git checkout -b hnd-4kq7m`. `start_timer`, keep the session id.
8. Three commits.
9. `update_milestone` to `in_testing`. `executed`.
10. Format, check, typecheck, tests, then a manual booking on staging.
11. `create_document`, `kind: test`, linked.
12. `toggle_checklist` for the four verified criteria.
13. `update_milestone` to `ready` with the fresh `updatedAt`.
14. `create_comment` with the three line handover.
15. `record_milestone_file_changes` with plain-language file summary if files changed.
16. `stop_timer`.
17. Report and stop.

## Worked session, continuous

Input: "Build the whole booking project."

1. `get_agent_context`. Declare `Run contract: continuous, through the end of phase 2`.
2. Milestone 1 runs gates 2 to 11, hands over, reports three lines, `stop_timer`.
3. `get_milestone_board` again. Milestone 2, same phase. Re-enter at the read.
4. Milestone 2 reaches the Definition of Ready and fails: its dependency (payments account approval) is not done. Stop, report the trigger.

Two milestones of work, one honest stop, no silent guessing.
