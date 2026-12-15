# Skill relationships

The catalog is not a flat list to load wholesale. Skills form five layers:

```text
Router
  └─ Workflow (end-to-end delivery)
       ├─ Software-engineering judgement skills
       ├─ Project-management skills
       ├─ Communication skills
       └─ Domain masters → specialists
            ├─ Documentation
            ├─ Diagramming
            └─ Environments
```

## Composition rules

1. A **workflow** loads at most two specialists for the current step, then more only when a later step needs them.
2. A **master** skill routes within a domain. A specialist can be used without its master when the request is narrow and unambiguous.
3. **Software-engineering** skills produce decisions and record structures; they load project-management or documentation skills to persist the result, not the reverse.
4. **Project-management** skills bind work to milestones; they load documentation for briefs/specs and environment skills only when configuration is in scope.
5. Every skill assumes only its own folder is installed. A named companion is an enhancement, never a silent dependency.
6. Safety and tool-result rules are repeated in each skill's own words so a standalone install stays safe.

## Common compositions

| Goal | Load in order | Do not load |
|---|---|---|
| New client project | `new-project-setup` → `project-design` → `requirements-engineering` → `project-planning` → `technical-documentation` → `diagram-creation` (when a picture helps) → `environment-variable-management` | Release, security or code-review skills until that work starts |
| Write one setup guide | `documentation-master` → `technical-documentation` → `document-formatting` → `environment-documentation` if keys are involved | Project planning or diagram skills unless the document needs them |
| Fix a reported bug | `bug-investigation-workflow` → `bug-investigation` → `task-comments` → `testing-and-qa` → `feature-release-workflow` when shipping | Full new-project workflow |
| Change the architecture | `software-architecture` → `technical-decision-workflow` → `decision-management` → `diagram-editing` or `diagram-creation` → `documentation-maintenance` | Environment or completion skills unless the change reaches them |
| Add a new environment variable | `environment-variable-management` → `environment-security` → `environment-documentation` | Any tool claiming to set the value |
| Record changed files after build/fix | `file-change-recording` → `milestone-management` | `record_milestone_file_changes` only records staff-only metadata; it does not edit files or replace the test report/comment |
| Release a feature | `feature-release-workflow` → `testing-and-qa` → `release-management` → `deployment-planning` → `project-communication` → `project-completion-workflow` if closing | Documentation formatting deep-dive unless you are editing the release docs |
| Weekly status | `project-status-reporting` → `project-communication` → `project-messaging` or `task-comments` | Planning writers; this is read/report work |

## Master → specialist map

| Master | Specialists |
|---|---|
| `ultra-handoff-router` | all skills |
| `documentation-master` | `document-formatting`, `technical-documentation`, `documentation-linking`, `documentation-maintenance`, `documentation-review` |
| `diagram-master` | `diagram-creation`, `diagram-editing`, `diagram-types`, `diagramming-best-practices` |
| `project-communication` | `project-messaging`, `task-comments`, `mentions-and-notifications`, `decision-management` |
| `project-planning` | `project-design`, `milestone-management`, `phase-management`, `task-management`, `task-assignment`, `dependency-management`, `sprint-management`, `project-version-management`, `project-status-reporting` |

Environment skills are peers: management handles tool operations, configuration designs layouts across stacks, security governs secrets and exposure, documentation records setup.

## Capability dependencies

| To do this | Your grant needs | Project role may also require |
|---|---|---|
| Read any project content | `read` + project visibility | Membership in the project |
| Create/update documents, comments, messages, milestones, diagrams | `write` | Appropriate project role and tool-group mode |
| Upload and embed a file | `write` + `attach` | Allowed upload surface |
| Decide a change request | access to the commitment tool and the confirmation flow | A person performs the confirmation; the model cannot self-approve |
| Create environment or environment variable | `write` | Project admin/owner for environment creation |
| Lock/unlock milestone, archive/restore diagram | `write` | Project owner/admin |

See `registry/tools.md` for exact tool schemas and `registry/gaps.md` for operations with no MCP tool.
