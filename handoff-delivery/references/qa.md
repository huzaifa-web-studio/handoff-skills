# Quality and evidence

Testing in Handoff is not a formality before a status change. It is the proof that the milestone is what it says it is. A reviewer will read the report instead of re-running everything, so the report has to be worth trusting.

The rule underneath all of this: **a claim without a command, a count or an observation is not evidence.**

## The evidence bar

Every report answers four questions, in this order:

1. What was tested, against which criteria.
2. What was run, and what came back.
3. What was seen, in a behaviour a person could repeat.
4. What was not covered, and why.

A line like "tests pass" fails all four. A line like "`bun test booking` — 14 pass, 0 fail, and an overlapping booking was rejected with a 409 in staging" passes all four.

## Levels

Use the cheapest level that can prove the criterion, and do not claim a level you did not reach.

| Level | Proves | Cost |
| --- | --- | --- |
| Static | Types, lint, build, schema validity | Seconds. Always run. |
| Unit | One rule in isolation | Cheap. Add when a rule is easy to break |
| Integration | Two real parts together: API plus database, worker plus queue | Medium. The one agents skip |
| End to end | A user path through the real stack | Expensive. Use for the milestone's main outcome |
| Manual | A person doing the thing | Slow, but the only proof for some UX |
| Exploratory | What nobody wrote a test for | Unbounded. Timebox it |
| Accessibility | Keyboard path, labels, contrast, focus order | Cheap per page, easy to forget |
| Performance | A number under a stated condition | Only meaningful with a baseline |

A milestone whose only evidence is unit tests has not been verified, it has been unit tested.

## What to verify, by change type

| Change type | Minimum | Plus the failure path |
| --- | --- | --- |
| API or service | Typecheck, unit tests, one real request per path | An invalid request, and the error body |
| UI | Build, typecheck, the page renders, the interaction works, keyboard path | Empty state, error state, mobile width |
| Database or migration | Applies to a production-shaped copy, backfill runs, a read proves the new shape | Rollback described, or marked untested with the reason |
| Integration | A real request crosses the boundary, with an id or log line | Provider error, timeout, retry |
| Auth or permissions | Valid sign in, invalid sign in, protected route, session expiry | A second user requesting the first user's data by id |
| Config or infra | The app boots with only the declared keys, health check passes | A missing key fails loudly, not silently |
| Payments | Test mode end to end, webhook received, idempotent retry | Declined card, refund, duplicate webhook |
| Copy or content | The page renders the approved text, no placeholder, no broken link | Long copy, missing image, mobile width |
| AI feature | The evaluation set runs and scores, guardrails behave | Empty input, oversized input, provider unavailable |
| Dependency upgrade | Build, tests, the affected path | The thing the upgrade was supposed to fix |

## The checks a person would ask for

These are the ones an agent skips because they are not in the ticket. Pick the ones that apply, and say which you did.

- Empty state: no data, first use, zero results.
- Long input: 500 characters where 50 was expected, a 10 MB upload, a name with an apostrophe.
- Unicode and emoji in a name or a title.
- Permission denied: the action attempted by someone without the role.
- Expired session: the tab open overnight, the token expired mid-action.
- Slow network: throttled to 3G, the button pressed twice.
- Double submit: the form submitted twice, the webhook delivered twice.
- Back button after a submit, and refresh after a state change.
- Mobile width at 375 px, and a real touch target.
- Timezone: a slot or a date that crosses midnight.
- Concurrency: two people editing the same record.
- Restart: the server restarted between steps.

You do not need all twelve. You do need the ones the milestone's criteria depend on.

## Environments

Verify in the environment that matches the claim.

| Claim | Minimum environment |
| --- | --- |
| "The code is correct" | Local, with the repo's own commands |
| "It works" | The preview or staging deploy, with real data shape |
| "It is ready for the client" | Staging, on the URL the client will use |
| "It is live" | Production, with a smoke test |

Rules:

- If a staging environment exists, a milestone verified only locally is not verified. Say so in the report rather than implying more.
- Never run a destructive migration or a load test against production.
- Test with production-shaped data, not three tidy rows. Empty databases hide every ordering and pagination bug.
- If staging and production differ, name the difference in the report under Risks.

## The report

`create_document`, `kind: "test"`, linked with `milestoneId`. Template in `references/records.md`. It has four jobs:

1. State what was tested against which criterion.
2. Show the commands and the actual result.
3. List what was not covered and why.
4. Give the reviewer a short list of what to look at.

Keep it short enough to read. A report nobody finishes is the same as no report.

Record the environment precisely: branch, commit, the URL or container, the database, and the date. "Staging" alone is not reproducible in a week.

## Honest gaps

Every report has a **Not covered** section. An empty one is usually a lie.

Legitimate gaps:

- A browser or device you do not have.
- A provider sandbox that behaves differently from production.
- A path that needs a real customer or real money.
- A load condition you cannot reproduce.
- Something the milestone explicitly deferred.

Write the gap, the reason, and the risk it leaves. "Untested on Safari; the layout uses grid and subgrid, so there is a real risk of a reflow; please check on a Mac."

An honest gap is more useful than a false pass, and it is the thing that makes the rest of the report believable.

## Regression

You changed something. Something else may now be broken.

- Run the full suite, not only the new tests, when the change touches a shared area.
- Re-run the criteria of the *previous* milestone in the same phase if the change is underneath it.
- Keep a named smoke set: the five to ten checks that must always pass before a deploy. It belongs in the release plan, not in someone's memory.
- If a test was already failing before you started, say so and do not fix it silently inside this milestone. It is either in scope (change request) or it is not (note it).

## Bugs

There is no bug tracker in this tool set, and inventing one is a mistake. A defect lives in the place a reader will look:

| Defect | Where it goes |
| --- | --- |
| One defect that blocks a criterion | A comment on the milestone, plus the status. Fix it in the same milestone |
| One defect outside the criteria | A comment, or a line in the report under Risks |
| Several defects from an external review | A `review` document linking them, or a new milestone if the work is real |
| A defect in already accepted work | A new milestone. Accepted work is not reopened silently |
| A defect that needs a design decision | Blocked, with the question and the options |

Never create a "Known bugs" document and let it grow. A document nobody triages is where defects go to be forgotten.

### Severity, in plain words

| Severity | Meaning | Response |
| --- | --- | --- |
| Blocker | The milestone cannot be accepted | Fix now. Status reflects it |
| Major | A criterion fails, but there is a workaround | Fix now, or block with the trade-off stated |
| Minor | Cosmetic or edge case, criteria still hold | Note in the report, fix in a later milestone |
| Note | Not a defect, an observation | Report under Risks |

## Do not cheat the test

The failure modes are predictable:

- Weakening an assertion until it passes.
- Deleting or skipping a test that is inconvenient.
- Changing the expected value to match the actual behaviour.
- Mocking the thing the test was supposed to prove.
- Re-running until it goes green without finding the flake.
- Writing the report from the code instead of from the run.

If a test is wrong, say so, fix it deliberately, and say that you did. If a test is flaky, fix the flake or quarantine it with a named issue. A green suite that proves nothing is worse than a red one.

## UAT and acceptance

Acceptance is a person agreeing the milestone is what was asked for. It is not the agent deciding.

When the client or a senior is the acceptor:

1. The milestone is `ready`, not `done`.
2. The handover comment says what to look at, in two or three specific items.
3. If they need a script, provide one: numbered steps, the expected result, and where to report a problem. Keep it under ten steps.
4. Their reply is the record. Quote it in a comment and set `done` then, with `statusNote` naming who accepted and when.
5. If they accept with conditions, those conditions are either met in the same milestone or raised as a change request. Do not set `done` on a promise.

If the person explicitly delegates acceptance to the agent ("mark it done when you are happy"), that is allowed and must be stated in the handover: `Accepted by agent under delegated acceptance on <date>.`

## Release verification

A milestone verified in staging is not a release verified in production. The release has its own pass:

- The deploy completed and the version or commit is the expected one.
- The health check is green.
- The smoke set passes against the production URL.
- Logs show no new error class in the first minutes.
- The rollback was exercised, or is explicitly marked untested with the reason and the manual steps.

Record all five in the deployment report. `references/deployment.md` has the runbook.

## Anti-patterns

- A report with no command, no count and no observation.
- Verifying only the happy path when the criterion is about the failure path.
- Testing on an empty database and calling it done.
- Claiming a staging check that happened locally.
- Ticking a criterion because the code looks right.
- Hiding a known defect to reach `ready`.
- A test suite made green by deletion.
- A review document of twenty defects with no owner, no severity and no decision.
