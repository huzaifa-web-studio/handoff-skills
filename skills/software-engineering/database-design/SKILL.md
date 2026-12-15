---
name: database-design
description: >-
  Designs relational data models, constraints, indexes, migrations and ER diagrams, then records schema decisions and migration work in Ultra Handoff. Use for database design or review. MCP cannot connect to, inspect or migrate a database.
---

# Database Design

Start from access patterns and invariants, then model entities, keys, constraints, relationships and migration path. Record the design as a spec plus an ERD; treat execution as external work.

## When to use

- A feature needs a data model, schema review or migration plan.
- Constraints/indexes/relationship choices must be documented and diagrammed.

**Do not use for:** Running SQL, inspecting production DBs or deploying migrations via MCP (no tools exist).

## Scope and non-negotiable rules

- Separate logical model from physical DB choices; state assumptions and target engine if known.
- Prefer database-enforced invariants for integrity; document nullable/default/delete semantics.
- Migrations must be expand-then-contract for zero-downtime changes where applicable, with rollback/backfill plan.
- No DB inspection or DDL execution via MCP. Never claim migration ran. Use diagram tools for ERD (erd kind, entity shapes, cardinality) after catalog discovery.

## Inputs to establish

1. Use cases/access patterns, volume/growth assumptions, target DB engine/version if known.
2. Existing schema docs/diagrams; read them first.
3. Data sensitivity/retention constraints and migration environment.

## Workflow

1. Read existing schema docs/diagrams and linked requirements.
2. Model entities, attributes, keys; relationships/cardinality; normalise until justified denormalization for access patterns.
3. Define constraints, indexes tied to queries, concurrency/transactions, audit/retention.
4. Plan migration expand/backfill/verify/contract with rollback and data checks; record as milestone/checklist scope.
5. Create/update spec doc; create/update ERD via diagram-creation (discover catalog first). Link both to milestone.
6. Verify by read-back and cross-consistency between ERD fields and spec.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_diagram_catalog` / `get_diagram_template` | ERD shapes/fields/cardinality before diagram writes. |
| `create_document` / `update_document` | Schema spec and migration plan. |
| `create_diagram` / `edit_diagram` | ERD graph. |
| `create_milestone` / `update_milestone` | Migration work as milestone with verification checklist. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Keys: pick stable identifiers, define uniqueness; avoid natural keys that change.
- Nullability expresses absence, not lazy defaults.
- Index every high-volume access path deliberately; note write cost.
- Foreign key delete behaviour must be intentional (restrict/cascade/soft delete) and documented.
- Soft delete/purge/audit needs explicit retention and access rules.

## Validation

1. Every entity has PK, required fields/types, constraints, indexes justified by queries.
2. Every relationship has cardinality/FK and delete behaviour.
3. Migration plan has prechecks, backfill, verification, rollback and owner.
4. ERD and spec agree.

## Failure handling

- No DB access — label physical performance/index claims as proposed pending EXPLAIN/tests.
- Diagram write pending approval — report ERD pending.
- Doc stale — read/merge.

## Common mistakes

| Bad | Good |
|---|---|
| Drawing ERD with no cardinality/constraints | Add fields/keys and edge cardinality + spec constraints. |
| Big-bang destructive migration | Expand, backfill, verify, contract with rollback. |
| Claiming index improves performance without query data | Tie to access patterns and require measurement. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
