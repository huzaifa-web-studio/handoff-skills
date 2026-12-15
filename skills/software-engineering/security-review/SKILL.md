---
name: security-review
description: >-
  Threat-models features and reviews designs/code/processes for security risks: auth, tenant isolation, input handling, secrets, data protection, dependencies and abuse cases; records prioritized findings and remediation in Ultra Handoff. Use for security reviews and hardening plans. MCP cannot scan systems or read secrets.
---

# Security Review

Focus on realistic threats and concrete controls. Findings are severity-ranked with scenario, impact, evidence and remediation. Keep sensitive exploit detail internal; never put secret values in records or chat.

## When to use

- A feature/design/API/auth flow needs security review or threat modeling.
- A security finding, hardening milestone or secret-handling process must be recorded.

**Do not use for:** Penetration testing, live scanning, reading secrets or claiming compliance certification.

## Scope and non-negotiable rules

- No scanner, code repo, runtime or cloud access via MCP. Base review on supplied design/code and stated assumptions; label unverified areas.
- Never read or request actual secret values; inspect key metadata/flags via list_environment_keys only and recommend restricted handling.
- Shared docs are client visible; store sensitive findings in internal docs.
- Distinguish vulnerability (evidence) from risk/hypothesis; do not certify compliance or "secure".
- Scope expansion for fixes goes through change requests; remediation tracked as milestones/checklists with verification.

## Inputs to establish

1. Assets/data flows, actors, trust boundaries, entry points and deployment context.
2. Design docs, API spec, code/config excerpts, dependency list if relevant.
3. Compliance/regulatory constraints if real and supplied.

## Workflow

1. Read project docs/milestones; identify sensitive data and external integrations.
2. Build a lightweight threat model: assets → actors → boundaries → threats (STRIDE useful).
3. Review authenticationn/authorization/tenant isolation, input/output handling, secrets, session/CSRF, rate limiting/abuse, uploads, data exposure in logs/docs, dependency/supply chain, backup/audit.
4. Validate each finding against supplied evidence; mark confidence and missing checks.
5. Rank by severity/likelihood/impact with practical remediation and verification.
6. Document internally via create_document; summarize client-safe actions in comment if needed; create follow-up milestone/checklist and change request where scope changes.

## Tool usage

| Tool / operation | Rule |
|---|---|
| `get_document` / `list_documents` | Read architecture/API/security docs. |
| `list_environment_keys` | Key names, restricted flag, set status; no values. |
| `create_document` | Internal threat model/review; markdown. |
| `create_change_request` / `create_milestone` | Formal follow-up for material remediation scope. |

Universal result rules: a write is done only when the result reports `executed`. `approval_required` or `pending` means the person must still confirm; `throttled` means wait `retryAfterMs` and retry. Use one 8–64 character `clientNonce` per logical action and reuse it only for an identical retry. Never claim an operation succeeded without a supporting tool result. No delete tools exist.

## Decision rules

- Prioritize auth bypass, cross-tenant access, secret exposure, injection and destructive actions.
- Controls should be preventive/detective/recoverable; least privilege.
- Defense in depth; avoid security theater.
- Residual risk must have owner/acceptance; the agent cannot accept risk on behalf of the business.
- Secret exposure requires rotation outside Handoff, not only redaction.

## Validation

1. Threat model states assumptions/assets/boundaries.
2. Each finding has evidence/confidence, scenario, impact, severity, remediation and verification.
3. No secret values in any output; shared content is sanitized.
4. Unverified checks and compliance limits stated.

## Failure handling

- read denied — report review scope limitation.
- write pending — report findings in chat/internal and doc pending.
- evidence missing — label hypothesis, list needed validation.

## Common mistakes

| Bad | Good |
|---|---|
| Approving "no vulnerabilities" after doc review | State scope/limits and unverified tests. |
| Requesting prod keys to check config | Use metadata only; person manages values. |
| Publishing exploit details in shared doc | Keep internal; share only remediation summary. |

## Files in this skill

- [references/guide.md](references/guide.md) — detailed rules and edge cases.
- [templates/record.md](templates/record.md) — reusable artifact structure.
- [examples/example.md](examples/example.md) — worked scenario with verified tool inputs.
- [evals/evals.json](evals/evals.json) — six evaluation scenarios.
