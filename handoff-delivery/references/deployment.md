# Deployment and release

Deployment is where a project stops being a repository and becomes something a client can use. It is not a step at the end of a milestone. It is a milestone with its own criteria, its own evidence and its own rollback.

Three rules:

1. **A release is a milestone**, with acceptance criteria, a test report and a status.
2. **A deploy is not done when the command succeeds.** It is done when the smoke set passes in the target environment.
3. **Every deploy has a way back**, decided before it starts, not during the incident.

## The three documents

| Document | Kind | Visibility | Purpose |
| --- | --- | --- | --- |
| Release plan | `reference` | `internal` unless the client should see it | The order, the checks, the rollback, the owners |
| Deployment report | `test` | `shared` when the client wants proof | What was deployed, what was verified, what to watch |
| Release notes | `note` or `shared` | Client-facing when it ships features | What changed, in the client's language |

Small projects can fold the release plan into the release milestone description. Anything with a migration, a paid dependency or a client deadline gets its own document.

## Production readiness

Before a release milestone is allowed to start, these must be true. This is the Definition of Ready for a release.

- The feature milestones it ships are `done`, or explicitly listed as partial.
- Every production key is declared, and its value is set.
- The host, the domain and the TLS certificate are known and owned.
- The database migration is written, and has been run against a production-shaped copy.
- The rollback path exists and is written down: previous version, migration reversal or forward fix.
- A smoke set exists: five to ten checks that prove the app is alive.
- Monitoring or at least error visibility exists. If nothing watches it, nobody will know it broke.
- Backups exist for anything with data, and a restore has been attempted at least once.
- Someone is named as the person who watches the first hour.
- The client knows the release window and what will change for them.
- The staging environment matches production closely enough that a staging pass means something.
- The release notes are drafted.

A "no" here is a blocked release, not a note in the report. Say which one and who can clear it.

## The runbook

A runbook is a numbered sequence a person can follow under pressure, including a version of themselves who did not build it.

```markdown
# Release runbook: v1

Owner: <person> · Window: <date, time, timezone> · Expected duration: <n> min

## Before
1. Confirm CI is green on <commit>.
2. Confirm the release milestone is `in_testing` and the report is drafted.
3. Announce the start in <channel> to <person>.
4. Take a database snapshot or confirm the provider's point-in-time restore window.

## Deploy
5. Apply the migration: <exact command>. Watch for <the expected output>.
6. Deploy the app: <exact command>.
7. Confirm the deployed version: <how to read it>.

## Verify
8. Health check: <url> returns 200 with <expected body>.
9. Smoke set: <the five checks, each with its expected result>.
10. Logs: no new error class in the first five minutes.

## If it fails
11. Roll back: <exact command or dashboard path>.
12. Confirm the previous version is serving and the health check is green.
13. Announce the rollback to <person>, with what failed.

## After
14. Watch for <n> minutes. Named watcher: <person>.
15. Write the deployment report.
16. Post the release notes.
17. Update the project's production URL if it changed.
```

If a step cannot be written as a command or a dashboard path, it is not a step, it is a wish.

## Migrations

The migration is the part that does not roll back cleanly, so it gets its own discipline.

- **Expand, then contract.** Add the new column or table, deploy code that writes both, backfill, then remove the old one in a later release. Never rename or drop in the same deploy that changes the code that uses it.
- **Run it against a production-shaped copy first**, with realistic volume and dirty rows. An empty database proves nothing.
- **Make it idempotent or tracked.** A migration that runs twice should either be safe or refuse.
- **Time it.** A migration that locks a large table for ten minutes is a release decision, not a detail. Say the duration.
- **Backfill separately** from the schema change when the table is large.
- **Write the reversal**, and say honestly whether it was tested. A reversal that was never run is a guess, and the report says so.

Order in a release: snapshot → migrate → verify the new shape → deploy code → verify the app → backfill if deferred → verify again.

## Feature flags

Use one when the safe move is to ship the code dark and turn it on later.

- The flag has an owner and a removal date. A flag with no removal date is permanent code.
- The off state must be the safe state, and it must be tested.
- The flag is declared like a key, with a note explaining what it controls.
- Do not use a flag to avoid writing the rollback. It complements it.

## The smoke set

Five to ten checks that answer "is the product alive", not "is every feature perfect".

```markdown
| # | Check | Expected |
| --- | --- | --- |
| 1 | `GET /health` | 200, `{"ok":true}` |
| 2 | Home page loads | 200, hero text visible |
| 3 | Sign in with a test account | lands on the dashboard |
| 4 | Create and delete a draft booking | both succeed |
| 5 | Outbound email send | one message received in the test inbox |
| 6 | Error tracker receives a deliberate test error | event visible within 60s |
```

Run it after every deploy, including the boring ones. It is cheap, and it catches the environment mistake that a local pass cannot.

## Rollback

Decide the trigger before the deploy, so the decision is not made while stressed.

| Trigger | Action |
| --- | --- |
| Health check fails | Roll back immediately, no discussion |
| Smoke check fails on a core path | Roll back |
| A new error class appears and grows | Roll back unless the cause is known and small |
| A cosmetic issue | Do not roll back. Fix forward, or accept it |
| The migration is half-applied | Stop. Do not roll back code on a partial schema. Follow the migration's recovery section |

The rollback is not complete when the command returns. It is complete when the previous version is serving and the health check is green. Verify it, then say it happened.

If the rollback could not be tested before the release, that goes in the report under **Not covered**, with the manual steps. Saying it is untested is acceptable. Implying it is safe is not.

## Domains, DNS and TLS

The things that break a launch in the last ten minutes:

- The domain is registered to someone, and you know who.
- DNS is pointed where you think it is, and the TTL is known before the change.
- The certificate is valid and auto-renewing, or its expiry date is in the release notes.
- The canonical host redirects the others (www to apex, or the reverse).
- Email sending is verified for the domain: SPF, DKIM, DMARC. Without these, the booking confirmation lands in spam and the milestone "works" while failing.
- The production URL is written into the project's `productionUrl` field once it is real.

## Monitoring and the first hour

A release is not finished at the deploy. It is finished when the first hour is quiet.

Minimum:

- Errors are visible somewhere with a timestamp and a request id.
- Health check is polled by something, not by memory.
- Logs are retained long enough to investigate a report from tomorrow.
- One person is named as the watcher, with a window.

If the project has none of this, say so in the readiness checklist. Shipping blind is a decision a person makes, not a default an agent assumes.

## The deployment report

`create_document`, `kind: "test"`, linked to the release milestone. It records:

- What was deployed: commit, version, environment, time, who ran it.
- What was verified: the smoke set, with results.
- What the migration did, and how long it took.
- What was not verified, and the risk that leaves.
- What to watch, and for how long.
- Whether the rollback was exercised.

Template in `references/records.md`. `shared` when the client asked for proof of the release; `internal` otherwise.

## Release notes

The client reads this. Keep it in their language, not the code's.

```markdown
# Release: v1 — 14 Dec 2026

## What is new
- Visitors can book a slot from the site and get a confirmation email.
- The owner can sign in and see the day's bookings.

## What changed for you
- Bookings now require a phone number.

## Known issues
- Safari on iPad shows the calendar one row short. Tracked, fix in v1.1.

## What is next
- Deposits and reminders, planned for v1.1.
```

Do not list commits. Do not list files. A client reads outcomes and consequences.

## Status and acceptance

| Stage | Status | Evidence |
| --- | --- | --- |
| Release work underway | `in_development` | Branch |
| Deployed to staging, verifying | `in_testing` | Staging report |
| Staging verified, waiting to go live | `ready` | Test report |
| Live, smoke passed, report written | `done` after acceptance | Deployment report |
| Live but with an unverified rollback | `ready`, not `done` | Report names the gap |

Production being green is evidence for acceptance, not acceptance itself. If the person delegated acceptance, say so in the handover.

## Incidents

When production breaks after a release:

1. **Stabilise first.** Roll back, or turn the flag off. Diagnosis comes after the product is serving.
2. **Say it.** One comment naming what is broken, since when, and who is acting.
3. **Stop the timer? No.** Keep it running if you are working the incident, and note what it is.
4. **Write the post-incident note** once it is stable: what happened, the timeline, the cause, the fix, what prevents a repeat. Kind `note`, `internal`, unless the client should read it.
5. **A fix that is new scope** is a change request, even in an incident. A fix that restores the accepted behaviour is not.

## Appendices

Platform specifics. Confirm flags against the installed CLI version before running; these are the common forms.

### Cloudflare Workers

```bash
npx wrangler deploy                  # production
npx wrangler versions upload         # upload without shifting traffic
npx wrangler versions deploy         # shift traffic to a version
npx wrangler rollback                # back to the previous version
npx wrangler tail                    # live logs
npx wrangler secret put KEY          # set a secret value (person runs this)
npx wrangler d1 migrations apply DB --remote
```

- Preview and staging come from a `--env` in the wrangler config. Keep the production config and the staging config in the same file so they cannot drift.
- `wrangler secret put` prompts for the value. That is the pattern: the value is typed by a person, never written by the agent.
- D1 migrations are ordered files under a migrations directory; the remote apply is the production step.
- A Worker with a cron trigger needs the trigger verified, not just the HTTP route.
- Rollback restores code, not data. A D1 migration still needs its own reversal.

### Vercel

```bash
vercel                     # preview deploy
vercel --prod              # production deploy
vercel env add KEY         # set an environment variable per environment
vercel rollback            # back to a previous deployment
vercel logs <deployment>
```

- Every branch gets a preview URL. Verify on the preview before promoting.
- Environment variables are per environment; setting one in Preview does not set Production.
- The build is the artifact. If the build is green locally and red there, it is a dependency or an environment difference, not a mystery.
- Domain and certificate management live in the project settings; confirm the alias points at the production deployment after a promote.

### Netlify

```bash
netlify deploy --build --prod
netlify env:set KEY value --context production
netlify open:admin
```

- Deploy contexts (production, deploy-preview, branch-deploy) carry their own environment values.
- Rolling back is a restore of a previous deploy from the Deploys list; there is no stable CLI rollback to rely on, so write the dashboard path in the runbook.
- Redirects and headers live in config files; a redirect that works in preview and fails in production is almost always a context difference.

### Anything self-hosted

- The runbook names the host, the service manager, the port, the health endpoint and the log location.
- A deploy is a restart, and a restart is where the environment file is read. A missing key shows up here and nowhere else.
- Take the snapshot before the migration, and know the restore command.

## Anti-patterns

- Deploying without a rollback, then inventing one during the incident.
- A release note that is a commit log.
- A migration run against production for the first time during the release.
- A staging environment that shares a database with production.
- Marking a release `done` because the deploy command exited zero.
- Leaving a feature flag on with no removal date.
- Sending production email from an unverified domain and calling the milestone complete.
- Watching nothing, then learning about the outage from the client.
