# Architecture Record Template

Use this structure inside a Handoff document (`create_document`, `kind: "reference"`).
Keep client-internal details in an `internal` document.

```markdown
# Architecture — <Project / Capability>

Status: draft | proposed | agreed-by-team (state basis) | superseded
Last updated: YYYY-MM-DD
Author/owner: <name or "unassigned">
Scope: <one sentence: what this architecture covers and what it excludes>

## 1. Context and constraints
- Users and primary jobs:
- Existing systems and assets (existing / planned / assumed):
- Constraints (budget, deadline, stack, compliance, team):
- Explicit non-goals:

## 2. System overview
<Short narrative of the major parts and how a request flows.>

```mermaid
flowchart LR
  U[User] --> W[Web app]
  W --> A[API]
  A --> D[(Database)]
```
(Diagram lives in Handoff via `create_diagram` kind `architecture`; id: `<diagram id>`.)

## 3. Components and responsibilities
| Component | Responsibility | Status | Owns data? | Notes |
|---|---|---|---|---|
| Web app | Booking UI | planned | No | |
| API | Validation, availability, booking | planned | No | |
| Postgres | Bookings, services, customers | planned | Yes | Managed |

## 4. Key flows
### Flow: <e.g. Create booking>
1. ...
2. ...
Failure paths / retries / idempotency:

## 5. Non-functional requirements
| Attribute | Target | How verified | Status |
|---|---|---|---|
| Performance | p95 < 800 ms @ 50 users | Load test (planned) | not run |
| Availability | 99.5% monthly | Monitoring (planned) | assumed |
| Security | No card data on servers | Hosted checkout design | proposed |
| Recovery | RPO 24h / RTO 4h | Restore drill (planned) | not run |

## 6. Decisions (ADRs)
### ADR-001: <Decision title>
- Status: proposed | accepted-by-team | superseded
- Context:
- Options considered:
  - A: pros / cons
  - B: pros / cons
- Decision:
- Consequences:
- Verification needed:

## 7. Configuration and environments
| Env var / config | Environment(s) | Purpose | Restricted? | Set? |
|---|---|---|---|---|
| `$DATABASE_URL` | staging, production | App DB connection | yes | declared, value set by admin |

(Declared with `create_environment_variable`; never include values.)

## 8. Risks and mitigations
| Risk | Likelihood | Impact | Mitigation / trigger | Owner |
|---|---|---|---|---|

## 9. Assumptions (not facts)
- A1: ...

## 10. Open questions
| # | Question | Blocks what | Owner / needed by |
|---|---|---|---|

## 11. Verification status
- Written/read back in Handoff: <what was read back>
- Verified in repository / runtime outside MCP: none | <evidence>
- Not verified: ...
```

## Milestone acceptance checklist pattern

Put only in a milestone `description` (these are the tracked checkboxes):

```markdown
## Acceptance criteria
- [ ] Architecture diagram in Handoff matches the deployed component list
- [ ] Booking creation is idempotent on retry (verified test command recorded)
- [ ] Overlapping booking is rejected by a database constraint (test evidence linked)
- [ ] `$DATABASE_URL` is present on staging and production (value set in app)
```
