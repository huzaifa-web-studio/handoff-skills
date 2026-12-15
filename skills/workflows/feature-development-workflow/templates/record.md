# Feature Development Record

Reusable structure for reporting and recording a feature workflow. Not a Handoff object type.

## 1. Existing state inspected

| Read | Result |
| --- | --- |
| Project | `prj_...` — name, capabilities |
| Relevant milestones | ids, titles, phases, statuses, lock state |
| Facets | phase numbers, versions, tags |
| Existing docs | titles, kinds, visibility, ids |
| Existing diagrams | titles, kinds, visibility, ids |
| Overlap decision | new milestone / update existing / change request |

## 2. Scope classification

- Type: new feature / refinement inside agreed scope / scope change
- If scope change: change request id `cr_...`, status, decision (`accept` / `decline`), decided by, date.
- Blocked until decision: yes/no

## 3. Requirements document

- Title:
- Kind: `requirement`
- Visibility: `shared` / `internal`
- Document id: `doc_...`
- Summary: problem, outcome, acceptance criteria, out of scope, open questions.

## 4. Design artifacts (optional)

| Artifact | Title | Kind / diagram kind | Visibility | Id | Why needed |
| --- | --- | --- | --- | --- | --- |
| Design note | | reference/note | internal | `doc_...` | |
| Diagram | | sequence/flowchart/erd/... | internal/shared | `dia_...` | |

Diagram discovery completed: catalog / shapes / template (yes/no).

## 5. Milestones and phases

| Milestone id | Title | Phase | Version | Status | Owner (existing member) | Depends on (text) |
| --- | --- | --- | --- | --- | --- | --- |
| `mil_...` | | 1 | | todo | | |

### Milestone description

```markdown
## Outcome
...

## Context
...

## Definition of done
...

## Acceptance criteria
- [ ] ...

## Technical notes
...

## Dependencies
...

## Evidence
...
```

## 6. Assignment

- `suggest_assignees` inputs (skills / text):
- Returned candidate ids and reasons:
- Chosen `assigneeUserIds` (complete set):
- Unassigned reason, if any:

## 7. Implementation notes (external work, recorded only)

| Date | What changed | Evidence / link | Recorded as |
| --- | --- | --- | --- |
| | | | comment / note doc / test doc |

Environment keys referenced: `$KEY` (name only). Value set: yes/no/unknown.

## 8. Acceptance and status

- Acceptance criteria checked (item ids):
- Evidence document (`kind: test`) id:
- Status transitions with result:
  - `in_development` — executed / pending
  - `in_testing` — executed / pending
  - `ready` — executed / pending
  - `done` — only if acceptance recorded and authorized: who/when
- Not done externally:

## 9. Verification reads

- [ ] `get_milestone` confirms description, checklist, links, status
- [ ] `list_milestones` confirms phase/version placement
- [ ] `list_documents` / `get_document` confirms requirement and evidence docs
- [ ] `list_diagrams` / `get_diagram` confirms diagram (if any)
- [ ] `list_comments` confirms posted update (if any)
- Pending approvals:
- Open questions:
