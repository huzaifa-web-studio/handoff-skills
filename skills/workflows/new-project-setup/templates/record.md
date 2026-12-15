# Project Setup Record

Use this structure for the hand-off summary returned after setup. It is a chat/record template, not a Handoff object type.

## 1. Discovery summary

- **Business idea / outcome:**
- **Users:**
- **Must-haves:**
- **Out of scope:**
- **Constraints:**
- **Assumptions (labelled):**
- **Open questions:**

## 2. Project

| Field | Value |
| --- | --- |
| Project id | `prj_...` |
| Name / slug | |
| Visibility of client docs | shared / internal |
| Delivery links | only verified URLs, or "not provided" |
| Create result | executed / pending |

## 3. Documents created

| Title | Kind | Visibility | Linked milestone | Document id | Status |
| --- | --- | --- | --- | --- | --- |
| Project brief | requirement | | project-level | `doc_...` | executed |
| Requirements | requirement | | | | |
| Architecture notes | reference | | | | |

## 4. Diagram (if any)

- Title, kind, visibility, diagram id, creation status (`executed` only if confirmed).
- Catalog/shapes/template checked: yes/no.

## 5. Phase plan

| Phase number | Goal (documented in project notes) | Milestones |
| --- | --- | --- |
| 1 | | |

## 6. Milestones

| # | Title | Phase | Version | Status | Milestone id | Checklist count | Dependencies (text) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | | 1 | | todo | `mil_...` | 3–7 | |

### First milestone description template

```markdown
## Outcome
...

## Context
...

## Definition of done
...

## Acceptance criteria
- [ ] ...
- [ ] ...
- [ ] ...

## Technical notes
...

## Dependencies
...

## Evidence
...
```

## 7. Environments and key names

| Environment | Environment id | Key | Note | Restricted | Value set |
| --- | --- | --- | --- | --- | --- |
| Development | `env_...` | `DATABASE_URL` | Where to get it | true | No — person sets in app |

No secret value is ever recorded here.

## 8. First iteration

- Milestone id / title:
- Primary requirement linked:
- Assignees (existing members only, or "unassigned"):
- Start prompt for next session:

## 9. Verification

- [ ] `list_milestones` confirms all milestones and phases
- [ ] `get_milestone` confirms checklist ids and linked docs on first milestone
- [ ] `list_documents` / `get_document` confirms visibility and body
- [ ] `list_milestone_facets` confirms phase/version values
- [ ] `list_environments` / `list_environment_keys` confirms key declarations
- [ ] `list_diagrams` / `get_diagram` confirms diagram (if created)
- Pending approvals:
- Items not created and why:
