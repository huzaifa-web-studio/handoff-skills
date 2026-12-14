# Planning

Planning turns a sentence into a project a person can run. The output is not a task list. It is a small number of outcome-sized milestones, a brief a client could read, an order that cannot be misread, and the risks written down before they cost anything.

A good plan answers four questions a stranger will ask on day three: what are we building, what is next, what could stop us, and how will we know it works.

## 1. Intake

Ask at most five questions, and only the ones that change the plan. A model's instinct is to start creating structure from a vague sentence. Resist that.

| Question | Why it changes the plan |
| --- | --- |
| What is the one outcome that makes this a success? | Sets the milestone spine |
| Who uses it, and who accepts it? | Sets visibility, review gates, tone of the brief |
| What is must-have versus later? | Sets phase 1 versus phase 2 |
| What already exists that this must fit? | Sets integration work, constraints, migration |
| When does it need to work, and what is the constraint? | Sets estimate, milestone count, release scope |

If the person already answered something, do not re-ask it. If they gave one sentence and clearly want speed, proceed and write your assumptions into the brief under **Assumptions**. A stated assumption a person can correct beats a silent guess.

Example. "I want a booking site for my barber shop."

Do not create fourteen milestones. Ask:

> Before I plan: is this one shop's booking page, or a multi-shop platform? Do customers pay a deposit online? And is the first release the booking flow only, or booking plus the owner's calendar?

Three questions, each one changes the plan.

### What to capture before you plan

| Field | Why |
| --- | --- |
| Business outcome | The reason the project exists |
| Primary users and their job | Decides flows, not features |
| Acceptor | Who says "accepted", and how they will check |
| Existing systems | Constraints, data to migrate, integrations |
| Non-negotiables | Stack, hosting, compliance, brand, deadline |
| Budget shape | Fixed scope, phased, or retainer; never a rate |
| Unknowns | What must be discovered before it can be built |

Anything you cannot get, you assume and label. Anything you cannot assume safely becomes an open question with a default you will take.

## 2. Artifacts by project size

Do not drown a small job. Do not starve a large one.

| Size | Brief | Spec / architecture | Dependency table | Risk register | Env matrix | Release plan | Milestones |
| --- | --- | --- | --- | --- | --- | --- | --- |
| One flow, ~1 week | Yes | No | No | No | Only if it needs keys | No | 3 to 5 |
| Small product, a few weeks | Yes | Short | Yes | Short | Yes | No | 5 to 8 |
| Medium product | Yes | Yes | Yes | Yes | Yes | Yes | 8 to 15 |
| Large / multi-release | Yes, for v1 | Yes, for v1 | Yes | Yes | Yes | Yes, v1 only | Plan v1, name the rest |

Rules:

- The brief is always one document. It is the contract.
- A spec is only worth writing when a decision inside it would otherwise be guessed wrong: data model, auth model, integration contract, tenancy, money handling, file storage, realtime.
- A release plan is only worth writing when a release has an order, a rollback and a go-live gate.
- Any artifact you create must be one a person will reopen. If nobody will, put the content in the milestone description instead.

## 3. The brief

One `requirement` document, `shared` when the client should read it. Template in `references/records.md`. Sections: goal, definition of done, who uses it, must have, later, constraints, out of scope, assumptions, open questions.

Keep it under a page. Every section answers a question a reviewer will ask later. "Out of scope" is the section that saves the project, because it is the one a client reads before asking for something.

## 4. Size by outcome

The test is simple: can a person accept or reject this milestone on its own, without waiting for another one?

| Project size | Milestones | Phases |
| --- | --- | --- |
| One flow, one week (landing page, small tool) | 3 to 5 | 1 |
| Small product, a few weeks (booking flow, client portal) | 5 to 8 | 2 |
| Medium product (dashboard, accounts, billing) | 8 to 15 | 2 to 4 |
| Anything larger | Split into releases by `version`, plan only the first | |

Rules that keep a plan readable:

- One milestone delivers one user-visible outcome. "A visitor can book a slot" is a milestone. "Create the bookings table" is a step inside it.
- Do not split by layer. A milestone may contain schema, API and UI together, because that is what makes it demonstrable.
- Do not create a milestone for setup, tooling, config or refactoring unless a person must approve that decision. Fold it into the first milestone that needs it.
- If a milestone cannot be tested without the next one, merge them.
- If a milestone is mostly mechanical repetition, group the repetition instead of writing ten.
- A phase is a coherent release slice, not a week number. Phase 1 should be shippable and demoable.
- The first milestone of a greenfield build should be a walking skeleton: the thinnest end-to-end path through the real stack, deployed to a real environment. It proves the plumbing before the features arrive.

Bad granularity, eighteen milestones: set up repo, add database, create users table, create auth model, add login endpoint, add login page, add logout, add session guard, add booking table, add booking endpoint, add booking page, add calendar, style calendar, add emails, add email template, deploy, write tests, write docs.

Good granularity, five milestones:

1. A visitor can see the shop and its services on a public page.
2. A visitor can pick a slot and submit a booking, and the owner receives it.
3. The owner can sign in and manage the day's bookings.
4. A confirmation and a reminder reach the customer by email.
5. The site is live in production with the booking flow working end to end.

Each one is demonstrable, testable and acceptable on its own.

## 5. Sequence it

A list of milestones is not a plan. The order is the plan.

Write the sequence into three places:

- `phaseNumber` on every milestone, so the board groups them.
- A dependency table in the spec or the brief appendix.
- One sentence in each milestone's **Dependencies** section, naming what must land first.

Dependency table:

| Milestone | Depends on | Why | Parallel with |
| --- | --- | --- | --- |
| 3 Owner manages bookings | 2 Booking submit | Needs real bookings to manage | 4 Email |
| 4 Email confirmation | 2 Booking submit | Needs a booking event to send | 3 Owner |
| 5 Production deploy | 1, 2, 3, 4 | Ships the whole flow | — |

Then state the critical path, the chain that decides the end date:

> Critical path: public page → booking submit → owner dashboard → production deploy. Email runs in parallel with the owner dashboard.

### Sequencing strategies

Pick one and say which you picked. Mixing them silently is how plans get argued about later.

| Strategy | Use when | Shape |
| --- | --- | --- |
| Walking skeleton | Greenfield, unknown stack | Thinnest end-to-end path first, then widen |
| Risk-first | One unknown could sink the project | Spike or hardest integration in phase 1 |
| Value-first | Client needs to see something early | The most demoable outcome first |
| Dependency-ordered | Hard technical chain | Follow the chain, parallelise the leaves |
| Contract-first | Two systems or teams | Agree the interface, then build both sides |
| Thin vertical slice | Large surface, many roles | One role's full journey per milestone |

### Parallel lanes

When two milestones can run at once, say so explicitly, including who owns each and what they must not touch. Two agents editing the same area is not parallelism, it is a merge conflict with a schedule.

## 6. Discover before you commit

Some work cannot be planned until a question is answered. Do not guess an architecture into a milestone. Create a **discovery milestone** instead:

- Title: "Decide <the thing>", for example "Decide the tenancy model".
- Outcome: a short decision document with the chosen option, the rejected options and why.
- Timebox: small, `estimateMinutes` set, never open-ended.
- Deliverable: a `note` document, `internal`, linked to the milestone, plus the milestones that follow get written after it.

A discovery milestone is a real milestone. It gets a status, a branch if there is code, and a test report if there is something to verify. It is not a reason to sit still.

When to use one:

- The data model is unclear and changing it later is expensive.
- A third-party integration's behaviour is unknown.
- The client has not decided between two materially different products.
- A migration's volume or shape is unknown.

## 7. Estimate honestly

`estimateMinutes` feeds the client's time view. It is a guess you are willing to defend, not a target, and not a number chosen to look good.

Estimate the **verification cost**, not the typing cost. An agent types fast; what takes time is getting it right, testing it, fixing what testing found, and writing it up.

| Work type | Typical range | Notes |
| --- | --- | --- |
| Static page or content section | 120 to 300 | Add time for copy and images you do not have |
| One CRUD flow, UI plus API plus data | 240 to 480 | Doubles if auth or permissions are involved |
| Authentication and session handling | 480 to 900 | Includes the failure paths people forget |
| Payments or money handling | 600 to 1200 | Includes webhooks, refunds, idempotency, test mode |
| Third-party integration | 300 to 900 | Uncertain. Estimate the spike separately |
| Data migration | 300 to 900 | Scales with edge cases, not row count |
| Realtime feature | 480 to 900 | Connection handling is where the time goes |
| Deployment and go-live | 240 to 480 | Higher for the first release of a project |
| Performance or accessibility pass | 240 to 600 | Only after there is something to measure |

Then apply the multipliers a senior PM applies:

- **Unknown stack or first time on the platform:** ×1.5.
- **Client-supplied content or design not yet received:** add a waiting milestone, do not pad silently.
- **Hard deadline with no slack:** say so in the brief under Constraints. Do not hide it in the estimate.
- **Existing codebase with no tests:** ×1.3, because verification is slower.

A milestone with no estimate is allowed, but then say why in the description. A milestone with a fake estimate is worse than one with none.

## 8. Write the risks down

A risk register is what separates a plan from a wish. It lives in the brief as a table, or in the spec for medium and large projects.

| Risk | Likelihood | Impact | Mitigation | Trigger to act | Owner |
| --- | --- | --- | --- | --- | --- |
| Payment provider rejects the business type | Medium | High | Confirm before phase 2 | Account not approved by the phase 2 start | Person |
| Client content arrives late | High | Medium | Placeholder copy, swap milestone | Content missing at phase 1 review | Person |
| Existing data is dirtier than expected | Medium | High | Profile the data in the discovery milestone | More than 5% unparseable | Agent |
| Third-party API rate limits | Low | Medium | Cache, queue, backoff | 429s in staging | Agent |

Rules:

- Every risk has an owner. "The team" is not an owner.
- Every risk has a trigger, the observable event that turns it from a risk into a problem.
- If a risk would change the plan, it belongs in the plan, not in a comment nobody reads.
- Review the register at each phase boundary. A register that never changes was never real.

## 9. Patterns by project type

Use these as starting spines, then cut or add. Each is a shape, not a template to paste.

| Project type | Phase 1 spine | Phase 2 spine | Watch for |
| --- | --- | --- | --- |
| Marketing site | Pages render, content editable, contact form sends, analytics, deploy | SEO pass, performance, CMS handover | Content delays, SEO decisions, image weight |
| Booking or reservation | Public availability, submit booking, owner view | Payments, reminders, cancellation, timezones | Timezones, double booking, no-show rules |
| SaaS or portal | Sign up and sign in, first core action, dashboard | Billing, roles, settings, notifications | Auth edge cases, tenancy, password reset |
| Ecommerce | Catalogue, cart, checkout, order confirmation | Payments live, shipping, returns, admin | Tax, stock, idempotent payment webhooks |
| API or integration | Contract, happy path, auth, errors, docs | Rate limits, retries, versioning, monitoring | Contract drift, error semantics, timeouts |
| Dashboard or reporting | Data source connected, one chart end to end | Filters, exports, scheduled reports | Data volume, definitions of a metric, freshness |
| Migration or replatform | Inventory, shadow run, cutover plan | Cleanup, decommission, training | Hidden dependencies, rollback, data parity |
| AI feature | One prompt path end to end, evaluation set, guardrails | Cost, latency, fallbacks, feedback loop | Non-determinism, evaluation method, cost per call |
| Mobile app | Core screen, navigation, data, build pipeline | Store assets, release, crash reporting | Store review time, device matrix, permissions |

The AI feature row deserves a note, because it fails differently from the rest. It needs a named evaluation method before it needs a UI, and the acceptance criteria have to describe behaviour on a fixed set of inputs, not "the answer is good".

## 10. Phases and versions

- `phaseNumber` is the release slice. Keep it 1 to 4 in most projects.
- `version` is the release label, for example `v1`. Use it when the project ships in releases a client will name.
- Phase 1 must be demoable. If it is only "foundations", the client has nothing to react to and will react to the wrong thing later.
- Do not plan phase 3 in detail. Plan the phase you are about to start, and name the rest.
- A phase boundary is a natural checkpoint. Report at it even in continuous mode.

## 11. Present the plan before creating it

For anything beyond a two milestone change, show it in chat first:

- The brief in five lines.
- The phase list, with milestone names and one line each.
- The dependency order and the critical path.
- The acceptance checklist of the first milestone.
- The risks that could change the plan.
- Your assumptions and open questions.

Then create. This is the moment the person can redirect cheaply, before forty writes and a week of work. It is also the moment you earn trust, because the plan is readable before it is real.

In continuous mode this is still the gate. The contract decides what happens after the first milestone, not whether the plan gets reviewed.

## Plan health check

Run this before you mass-create. Any "no" means fix the plan, not the wording.

- Every milestone has an outcome a user could observe.
- Every milestone has 3 to 7 falsifiable criteria.
- No milestone depends on one that is planned later.
- The dependency graph has no cycle.
- Phase 1 is demoable on its own.
- The first milestone of a greenfield build is a walking skeleton.
- No milestone needs more than roughly two agent sessions.
- Every milestone names how it will be verified.
- Every unknown that could change architecture has a discovery milestone.
- Every risk that could move the date has an owner and a trigger.
- The out-of-scope list exists and is specific.
- Every estimate is one you would defend, or absent with a reason.

## Planning checklist

- The request was expanded with at most five questions, or the assumptions are written down.
- The project exists once, with identity, a one line description and real links.
- The brief is one shared requirement document under a page.
- The artifact set matches the project size.
- Milestones are outcome-sized and independently acceptable.
- The sequence, dependencies and critical path are written down.
- Risks have owners and triggers.
- Phases, estimates, assignees and due dates are set only where they mean something.
- The plan was shown to the person before mass creation.
