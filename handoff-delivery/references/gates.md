# Gates

The gate is the only thing standing between this skill and a task list. Twelve steps, in order, each with a pass condition. A step whose result is not `executed` has not happened, and the next step does not start.

Read this file once per session, before the first write. Then follow it without improvising.

## The run contract

The person's prompt decides how far one session goes. The agent decides nothing about that silently.

| Prompt shape | Contract | What happens |
| --- | --- | --- |
| Names one milestone, or says "start on X", "fix X", "test X" | `single` | One milestone through the full gate, hand over, report, stop |
| "build the whole project", "do all of it", "keep going", "finish the phase" | `continuous` | Chains milestones, running **every gate for every milestone**, reporting three lines at each handover before continuing |
| Says nothing about scope, or is ambiguous | `checkpoint` | One milestone, then report and stop, with the assumption stated in one line |

Rules for the contract:

- **Declare it in the first reply**, in one line: `Run contract: single (one milestone, then I stop).` If you had to assume, say so: `I am treating this as checkpoint: one milestone, then I stop. Say "keep going" to chain them.`
- **Ambiguity is not permission.** A vague "build it" is `checkpoint`, never `continuous`. Continuous needs a word that means continue.
- **Continuous is scoped to a phase** unless the person said whole project. A phase is a release slice, and stopping at its boundary is where a human wants to look anyway.
- **Continuous never relaxes a gate.** It only removes the pause between milestones. All twelve steps still run, with the same evidence.
- **Continuous stops itself** on the first of: a Definition of Ready failure, a `blocked` status, an open change request, the same verification failing twice, a missing environment value, a phase boundary, or the person's next message. Say which one triggered it.

What stays identical in every contract:

- The status write lands before the first file edit.
- `in_testing` lands before the verification pass, not after.
- The test report exists before `ready`.
- `done` is never the agent's own call.
- One open milestone at a time.

## The twelve gates

| Gate | Do | Pass condition |
| --- | --- | --- |
| **G0 Context** | `get_agent_context` once | You know the person, the scopes, the approval modes and whether writes are blocked. `usage.writeBlocked` true means reads only, for the whole session. |
| **G1 Select** | `get_milestone_board` | Exactly one milestone chosen, named in your reply, with the phase it belongs to. Its dependencies are `done` or it is genuinely independent. |
| **G2 Read** | `get_milestone` once | You hold the checklist item ids, `branchName`, `updatedAt`, lock state, linked documents and any open change request. |
| **G3 Admit** | Definition of Ready, below | All eight checks pass, or you stopped and recorded why. |
| **G4 Start** | `update_milestone` `status: in_development` | The result is `executed`. Not `approval_required`, not `pending`. No file has been edited yet. |
| **G5 Workspace** | `git checkout` the milestone's branch, `start_timer` | You are on the branch named in the record, and you hold the timer session id. |
| **G6 Build** | Code, small commits | Each commit is one logical change that a person can read without the diff. |
| **G7 Freeze** | `update_milestone` `status: in_testing` | Result is `executed`, and the verification pass has not started yet. |
| **G8 Verify** | Run the repo's commands, then `create_document` `kind: test` | The report exists, is linked to the milestone, and contains commands, results, observations and gaps. |
| **G9 Evidence** | `toggle_checklist` with `checked: true` | Every tick corresponds to something you actually observed. No tick exists without evidence. |
| **G10 Hand over** | `update_milestone` `status: ready` with `expectedUpdatedAt` | Result is `executed` and the status is `ready`. `done` only when the person explicitly delegated acceptance, and the comment says so. |
| **G11 Report** | One `create_comment`, `stop_timer` | Three lines plus a link, timer stopped, and the next step named. |

G4 and G7 are the two gates that agents skip under pressure. They are also the two that make the whole record true. If you cannot land G4, you do not build — you report why.

### Resuming a milestone that is already moving

| You find it as | Start at | Because |
| --- | --- | --- |
| `todo` | G0 | Normal start |
| `in_development` | G2, then G5 | Status is already correct; do not rewrite it |
| `in_testing` | G2, then G8 | Verification is the work; do not go back to building without a defect |
| `ready` | G10, then G11 | Only acceptance or a new change request moves it |
| `in_review` | Report and wait | Someone else holds it |
| `blocked` | Read the blocker first | Do not start work around a decision that has not been made |
| `done` | Stop | Only a human reopens a done milestone |

## The status ladder

Each status is a promise to whoever reads the board next.

| Status | Promise | Entry artifact | Exit artifact |
| --- | --- | --- | --- |
| `todo` | Planned, nothing started | Outcome + criteria + phase | Owner, branch, DoR met |
| `in_development` | Someone is building it now | Owner, branch, timer | Code frozen, commit named |
| `in_testing` | Code frozen, verification running | Commit hash, plan of what to run | Test report, criteria decided |
| `ready` | Verified, waiting for a person | Test report linked, criteria ticked | A named reviewer or client |
| `in_review` | A specific person is looking at it | Reviewer named | Decision: accept, or change request |
| `blocked` | Needs a decision or an external change | `statusNote` + one comment with options | The decision itself |
| `done` | Accepted | Report + recorded acceptance | — |
| `cancelled` | Dropped on purpose | Stated reason | — |

`in_review` is not a waiting room. If nobody named is looking, the status is `ready`.

## Allowed transitions

| From | May move to | When |
| --- | --- | --- |
| `todo` | `in_development`, `blocked`, `cancelled` | G4; DoR failed; dropped with a reason |
| `in_development` | `in_testing`, `blocked`, `cancelled`, `todo` | G7; stuck; dropped; parked only if no commits and the person agrees |
| `in_testing` | `ready`, `in_development`, `blocked` | G10; a defect was found; stuck |
| `ready` | `in_review`, `done`, `in_development`, `blocked` | Reviewer picks it up; acceptance; a defect against an accepted criterion, or an accepted change request; a new blocker |
| `in_review` | `done`, `ready`, `in_development` | Accepted; review finished without acceptance; changes requested |
| `blocked` | `in_development`, `todo`, `cancelled` | The blocker cleared; never started; dropped |
| `done` | Human only | The agent never reopens a done milestone |
| `cancelled` | Human only | — |

## Forbidden transitions

| Transition | Why it is refused | Do this instead |
| --- | --- | --- |
| `todo` → `in_testing` | Nothing was built | G4, build, then G7 |
| `todo` → `ready` | Nothing was verified | Build and test first |
| `in_development` → `ready` | No verification happened | G7, then G8 |
| `in_testing` → `done` | No acceptance happened | G10 at most |
| anything → `done` without a report | The record is the proof | Write the report first |
| `blocked` → `ready` | The blocker was never resolved | Resolve it, then `in_development` |
| `ready` → `in_development` to add new scope | Reopening agreed work silently | A change request, then the decision, then reopen |
| `done` → anything | History is not rewritten | Ask a human to reopen |
| anything → `in_review` with no reviewer named | It is a lie about attention | Name the reviewer or use `ready` |

## Definition of Ready

A milestone is ready to start when all eight hold. If one fails, do not build a best guess — set `blocked`, or ask one question, and say which check failed.

1. **Outcome.** One sentence, with a subject a user could observe. "A visitor can book a slot", not "booking module".
2. **Criteria.** Three to seven `- [ ]` items, each falsifiable. If a tester could not make it fail, it is not a criterion.
3. **Dependencies.** Every dependency is named and its state known: `done`, in progress with the milestone named, or external with an owner.
4. **Owner.** An assignee, or the person who is driving this session. Unowned work is not ready.
5. **Branch.** `branchName` is present on the milestone. If it is empty, derive it from the reference once and write it with `update_milestone` before building.
6. **Access.** The repository is reachable, and every environment key this milestone needs either has a value or has an open request. A milestone that needs a key nobody has is not ready.
7. **Verification.** You know the exact commands, the environment they run in, and what a pass looks like. "It works" is not a method.
8. **Agreement.** No open change request, no locked-scope conflict, and no requirement you would have to guess at.

If the missing piece is a decision, ask one question. If it is an artifact, create it. If it is access, raise the environment request in `references/environments.md`. Do not start, then discover.

## Definition of Done

A milestone is done when a reader who was not there would accept it.

- Every criterion is ticked, or waived in writing by the person and the waiver is quoted in the handover.
- A `test` document is linked, with commands, counts, observations and gaps.
- Verification ran against an integration or staging environment when one exists, not only the developer machine.
- Known defects that contradict a criterion do not exist. Defects that do not contradict one are listed under Risks.
- The handover comment is posted.
- The status is `ready`, or `done` with acceptance recorded and attributed.
- The timer is stopped.
- Any environment key the next milestone needs is declared.

A release milestone adds: a deployment report, release notes, a rollback that was actually exercised or explicitly marked as untested, and a production smoke test.

## One milestone at a time

- One milestone in `in_development` per agent. Parallel **branches** are fine. Parallel half-built milestones are not.
- If the person asks for two at once, finish or park the first with a status and a note, then say so.
- Do not start a milestone whose dependency is not `done` because it "looks easy". That is how rework gets recorded as progress.
- When you hand over, re-read the board before picking the next one. The board may have changed while you were building.

## When a gate cannot land

| Situation | What to do |
| --- | --- |
| Status write returns `approval_required` or `pending` | Stop. Tell the person which approval is waiting and why the milestone matters. Do not edit files in the meantime. |
| Status write returns `stale` | Re-read the milestone once, confirm nothing material changed, retry with a new `clientNonce`. |
| Status write returns `throttled` | Use `retryAfterMs`. Do reads in the meantime, never another write. |
| No write scope at all | Say which tool is missing and stop. A blocked tool group is not a broken tool. |
| The person changes the requirement mid-build | Stop building. Change request first. See `references/blockers.md`. |

## Session end checklist

- No timer running.
- One handover comment, and no narration comments.
- Status is the honest one, not the optimistic one.
- Test report linked when the status is `ready` or beyond.
- The next milestone named, or the blocker named.
- The run contract reported: stopping, or continuing to which milestone.
