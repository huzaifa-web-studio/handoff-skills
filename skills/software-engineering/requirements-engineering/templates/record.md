# Requirements Record Template

## Document template — `create_document`, `kind: "requirement"`

Choose `visibility: "shared"` only when the client should read it.

```markdown
# Requirements — <Feature / Release>

Status: draft | proposed | agreed (state basis; never claim client approval without evidence)
Source: <request, meeting note, brief doc id>
Scope: <one sentence>

## Goal and users
- Outcome:
- Primary users:
- Secondary users:

## Functional requirements
| ID | Requirement | Source | Priority | Notes |
|---|---|---|---|---|
| FR-1 | Customer can view available slots for a service and date | brief | must | |
| FR-2 | Customer can submit a booking for an open slot | user | must | |
| FR-3 | Owner can see all bookings for a chosen day | brief | must | |

## Non-functional requirements
| ID | Requirement | Metric / target | Verification method | Status |
|---|---|---|---|---|
| NFR-1 | Booking creation latency | p95 < 800 ms @ 50 concurrent users | load test on staging | proposed, not run |
| NFR-2 | Availability | 99.5% monthly | uptime monitoring | proposed, not run |

## Constraints
- CON-1:

## Out of scope
- OOS-1:

## Assumptions (not confirmed)
- ASM-1: One timezone per shop. Impact if wrong: slot generation needs timezone selection.

## Open questions
| ID | Question | Blocks | Owner needed by |
|---|---|---|---|
| OQ-1 | Is owner login password or magic-link? | auth milestone | owner |

## Acceptance summary
Acceptance criteria for individual milestones live as `- [ ]` lines in each milestone description; see milestone ids below.

Linked milestones: `<milestone title>` (`mil_...`)
```

## Milestone checklist template — inside `create_milestone` / `update_milestone.description`

```markdown
## Context
<Why this milestone exists and what outcome it delivers.>

## Acceptance criteria
- [ ] Given an open slot, a customer booking succeeds and the slot is no longer offered
- [ ] The booked slot appears on the owner's day view for that date
- [ ] Submitting the same booking twice does not create two bookings
- [ ] Validation errors are shown for past dates and missing service

## Technical notes
- Likely touch points:
- Configuration/env keys needed: `$KEY_NAME` (declared in environment, value set by person)
- Out of scope for this milestone:

## Dependencies
- Requires: <milestone or external decision>
- Blocks: <milestone>
```

## Scope entry template — `create_scope_entry` / `update_scope_entry`

```markdown
### In scope
- ...

### Out of scope
- ...
```

## Change request template — `create_change_request`

```markdown
## What changed
<Delta from the agreed scope.>

## Why
<Reason from the requester.>

## Impact
- Scope:
- Milestones affected:
- Time/cost: <state if unknown>
- Risk:

## Proposed approach
...

## If declined
<What stays as originally agreed.>
```

## Comment template — `create_comment` (only when needed)

```markdown
Requirements update saved in **Requirements — <Feature>** (`doc_...`).

Open questions blocking scope:
1. <OQ-1> — needed from @[Name](user:<id>) by <date/event>

No approval or acceptance has been recorded; milestone criteria remain unchecked until verified.
```
