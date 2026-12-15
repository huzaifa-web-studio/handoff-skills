# Ultra Handoff skill catalog

49 skills. Install with `npx skills add huzaifa-web-studio/handoff-skills --skill <name>`.

| Category | Skill | Use it for | Related / load with | Scopes |
|---|---|---|---|---|
| Router | `ultra-handoff-router` | Routes cross-object Handoff requests to the smallest useful set of specialist skills and enforces connection, permission and truthfulness checks. |  | read |
| documentation | `documentation-master` | Chooses document types, visibility and workflow; routes writing, formatting, linking, maintenance and review. | document-formatting, technical-documentation, documentation-linking, documentation-review | read, write |
| documentation | `document-formatting` | Teaches the verified Handoff markdown dialect and how content becomes sanitized Plate blocks. | documentation-master, technical-documentation | read, write, attach |
| documentation | `technical-documentation` | Produces setup guides, API docs, specs, architecture docs, onboarding and release notes. | documentation-master, software-architecture, api-design | read, write |
| documentation | `documentation-linking` | Connects documents to milestones, chooses primary requirements and avoids broken or duplicate references. | documentation-master, milestone-management | read, write |
| documentation | `documentation-maintenance` | Safely updates long-lived documents with fresh reads, optimistic concurrency and minimal diffs. | documentation-master, documentation-review | read, write |
| documentation | `documentation-review` | Reviews docs for accuracy, completeness, audience, structure, stale claims and client visibility. | documentation-master, technical-documentation | read |
| diagramming | `diagram-master` | Routes diagram graph work: discover catalog, read state, choose creation/editing, validate and preserve collaboration history. | diagram-creation, diagram-editing, diagram-types, diagramming-best-practices | read, write |
| diagramming | `diagram-creation` | Creates diagrams from a complete graph or starter template with verified shapes, edges and layout. | diagram-master, diagram-types | read, write |
| diagramming | `diagram-editing` | Safely reads large graphs and applies atomic edits, graph replacement, layout and archive/restore. | diagram-master, diagram-types | read, write |
| diagramming | `diagram-types` | Explains the ten kinds and how to model software, data, flow, journey, sequence and deployment diagrams with supported shapes. | diagram-master, software-architecture, database-design | read, write |
| diagramming | `diagramming-best-practices` | Layout, naming, labels, density, accessibility and maintainability rules for useful diagrams. | diagram-master, documentation-review | read, write |
| environment | `environment-variable-management` | Manages environment and key metadata safely; values are person-managed and never visible to agents. | environment-configuration, environment-security | read, write |
| environment | `environment-configuration` | Designs variable layouts for local/dev/staging/production across software stacks. | environment-documentation, deployment-planning | read, write |
| environment | `environment-security` | Prevents secret leakage, chooses restricted flags, handles exposure incidents and least privilege. | environment-variable-management, security-review | read, write |
| environment | `environment-documentation` | Documents setup and config by key name, purpose and placeholder without values. | documentation-master, environment-configuration | read, write |
| communication | `project-messaging` | Sends concise direct/channel messages and reads threads with confirmation and idempotency. | project-communication, mentions-and-notifications | read, write |
| communication | `task-comments` | Uses milestone comments and replies for decisions, progress, blockers and handover without narration spam. | project-communication, task-management | read, write |
| communication | `mentions-and-notifications` | Resolves real member ids for mentions and reads notifications without inventing people or preferences. | project-messaging, task-assignment | read, write |
| communication | `project-communication` | Plans audience, visibility and cadence across comments, messages, docs and channels. | project-messaging, task-comments, project-status-reporting | read, write |
| communication | `decision-management` | Turns technical or scope decisions into clear records and formal change requests, respecting real approvals. | technical-decision-workflow, project-communication | read, write |
| project-management | `project-design` | Turns a business idea into users, requirements, features, constraints, integrations, risks and roadmap. | project-planning, requirements-engineering, software-architecture | read, write |
| project-management | `project-planning` | Builds an executable plan: artifacts, milestones, phases, owners, dependencies and validation. | project-design, milestone-management, phase-management, task-management, dependency-management, task-assignment | read, write |
| project-management | `milestone-management` | Creates and maintains outcome-sized milestones with scope, acceptance checklist, dates, estimates, tags and status. | project-planning, task-management, task-comments | read, write |
| project-management | `phase-management` | Groups milestones by phaseNumber and documents phase goals without inventing a phase entity. | milestone-management, project-planning | read, write |
| project-management | `task-management` | Models work steps honestly as scope entries, checklist items and milestone metadata because no task entity exists. | milestone-management, task-assignment | read, write |
| project-management | `task-assignment` | Chooses owners using real member data, suggest_assignees, workload/availability signals and stated uncertainty. | task-management, milestone-management | read, write |
| project-management | `dependency-management` | Makes dependencies explicit in milestone/scope prose and sequences work without a stored dependency graph. | project-planning, milestone-management | read, write |
| project-management | `sprint-management` | Runs bounded iterations via documented phase/version conventions without claiming sprint, capacity or velocity entities. | phase-management, project-status-reporting | read, write |
| project-management | `project-version-management` | Manages version labels consistently, release notes and milestone scoping without a version entity. | release-management, milestone-management | read, write |
| project-management | `project-status-reporting` | Produces evidence-based status reports from board, milestones, docs, comments and time. | project-communication, milestone-management | read |
| software-engineering | `software-architecture` | Evaluates architectural drivers, components, boundaries, tradeoffs and records decisions/architecture docs/diagrams. | technical-documentation, diagram-types, technical-decision-workflow | read, write |
| software-engineering | `requirements-engineering` | Elicits and specifies functional/non-functional requirements, assumptions, open questions and acceptance. | project-design, technical-documentation | read, write |
| software-engineering | `api-design` | Designs contracts, auth, errors, pagination, versioning and writes API specs/review follow-up. | technical-documentation, decision-management | read, write |
| software-engineering | `database-design` | Models entities, constraints, indexes, migrations and ER diagrams. | diagram-types, software-architecture | read, write |
| software-engineering | `code-review` | Structures evidence-based review findings, severity, questions and follow-up work. | testing-and-qa, task-comments | read, write |
| software-engineering | `testing-and-qa` | Plans risk-based test coverage, records evidence, gaps and defects, and moves milestone status honestly. | project-planning, milestone-management | read, write |
| software-engineering | `bug-investigation` | Runs disciplined symptom→repro→evidence→hypothesis→cause→fix/verification reasoning and records findings. | bug-investigation-workflow, testing-and-qa | read, write |
| software-engineering | `release-management` | Plans version scope, readiness, notes, go/no-go and rollback with external release execution constraints. | project-version-management, feature-release-workflow | read, write |
| software-engineering | `deployment-planning` | Writes deployment runbooks, prerequisites, migrations, smoke checks and rollback; MCP never deploys. | environment-configuration, release-management | read, write |
| software-engineering | `security-review` | Threat-models features, reviews auth/data/secrets/dependencies and records prioritized findings safely. | environment-security, code-review | read, write |
| workflows | `new-project-setup` | End-to-end setup from idea to brief, plan, docs, env key structure and verified first iteration. | project-design, project-planning, documentation-master, environment-variable-management | read, write |
| workflows | `feature-development-workflow` | End-to-end feature flow from inspection through requirements, design, plan, tasks, ownership, implementation records and acceptance. | project-planning, software-architecture, milestone-management, task-comments, testing-and-qa | read, write |
| workflows | `project-documentation-workflow` | Inventory, plan, author, link, review and publish a coherent docs set with diagrams. | documentation-master, diagram-master, documentation-review | read, write |
| workflows | `technical-decision-workflow` | Frames options/tradeoffs, records a decision, communicates it and creates follow-up work. | decision-management, software-architecture, documentation-master | read, write |
| workflows | `bug-investigation-workflow` | Coordinates bug intake, investigation evidence, fix planning, verification and communication. | bug-investigation, testing-and-qa, task-comments | read, write |
| workflows | `feature-release-workflow` | Coordinates scope freeze, evidence, release docs, runbook, communication, go/no-go and completion. | release-management, deployment-planning, testing-and-qa, project-communication | read, write |
| workflows | `project-completion-workflow` | Verifies completion criteria, closes open work, produces handover and archives only on confirmation. | project-status-reporting, documentation-review, milestone-management | read, write |
| project-management | `file-change-recording` | Records which files changed during a milestone and why in the staff-only Files changed tab using record_milestone_file_changes, with plain-language reason groups and sizes limits. | milestone-management, feature-development-workflow, task-comments, code-review | read, write |
