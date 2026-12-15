# Project design record

Use this as the working output before creating or updating Handoff records. Delete fields the user did not provide; never fill them with guesses silently.

## 1. Project identity

| Field | Value |
| --- | --- |
| Mode | create / update (existing id: `prj_...`) |
| Name | |
| Slug | lowercase, unique |
| Description (≤300 chars) | |
| Identity | `avatarKind`: icon / emoji / color, value from `catalog.avatarIcons` or supplied; or uploaded `logo` URL |
| Repository URL | only if supplied/verified |
| Development URL | only if supplied/verified |
| Staging URL | only if supplied/verified |
| Production URL | only if supplied/verified |

## 2. Design frame

| Area | Decision |
| --- | --- |
| Goal / outcome | |
| Definition of done | |
| Users and acceptor | |
| Must have (first release) | |
| Later | |
| Constraints | stack, hosting, deadline, compliance, data |
| Non-functional targets | performance, accessibility, browser/device, security, retention — or "not yet defined (owner)" |
| Integrations | service, purpose, failure behaviour, `$KEY` names only |
| Out of scope | |
| Assumptions | each correctable by the user |
| Open questions | question + default or owner |

## 3. Risks

| Risk | Likelihood | Impact | Mitigation | Trigger to act | Owner |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

## 4. Phase and version strategy (words only)

- First release phases: e.g. phase 1 = demoable core, phase 2 = later enhancements.
- Version labels: e.g. `v1.0.0` for first release, or none.
- Note: phases and versions are milestone fields, not entities. No records are created for them here.

## 5. Documents planned or written

| Title | Kind | Visibility | Action | Document id |
| --- | --- | --- | --- | --- |
| Project brief: <name> | requirement | shared / internal | create / update | doc_... |
| Spec: <name> (optional) | requirement / note | internal / shared | create / update | doc_... |

## 6. Brief markdown (passed to `create_document` / `update_document`)

```markdown
# Project brief: <name>

## Goal
What exists at the end that does not exist now.

## Definition of done
Three sentences maximum. A reader can decide "done".

## Who uses it
Roles, including who accepts the work.

## Must have
- Outcome 1
- Outcome 2

## Later
- Deliberately deferred item

## Constraints
Stack, hosting, integrations, deadline, compliance, data rules.

## Non-functional
- Checkable target, or "Not yet defined — owner: <name>"

## Integrations
- Service — purpose — failure behaviour — key names (`$KEY` references only)

## Out of scope
- Specific exclusion a reader might otherwise assume is included

## Assumptions
- Stated assumption the user can correct

## Open questions
- Question — default if unanswered / owner

## Risks
| Risk | Likelihood | Impact | Mitigation | Trigger | Owner |
| --- | --- | --- | --- | --- | --- |
```

## 7. Proposed tool calls

1. `get_agent_context`
2. `list_projects` / `get_project` (preflight)
3. `create_project` or `update_project` — exact payload, `clientNonce`
4. `create_document` or `update_document` — exact payload, `clientNonce`
5. Validation: `get_project`, `list_documents`, `get_document`

## 8. Open items to report

- What was executed and verified.
- What is awaiting approval (`approval_required` / `pending`).
- Assumptions, open questions and risks the person must confirm.
- Suggested next step: run `project-planning` to create milestones.
