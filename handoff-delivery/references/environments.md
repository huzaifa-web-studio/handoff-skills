# Environments and keys

An environment is where a version of the project runs: Development, Staging, Production. A key is a variable that environment needs. Handoff holds the **names and notes**, never the values.

The split is deliberate. The agent declares what is needed and why. A person fills the value in the app. A value never passes through a comment, a document or a chat message, because those are the places a secret leaks from.

## What the tools do

| Tool | Returns | Note |
| --- | --- | --- |
| `list_environments` | Names, ids, variable counts | Never a value |
| `list_environment_keys` | Key names, notes, `restricted` flag, whether a value is set | Never a value |
| `create_environment` | The new environment | Project admins and owners only. You may be refused |
| `create_environment_variable` | The key and its note | **No value parameter exists.** That is the point |

There is no tool that reads, copies, exports or sets a value. If you find yourself looking for one, you have misunderstood the model.

## When to create an environment

Create environments when the project will actually use them, not speculatively.

| Project | Environments |
| --- | --- |
| Static site on a host with previews | Production only |
| App with a database and auth | Development, Production |
| Client work with a review step | Development, Staging, Production |
| Anything with payments | All three, and never a live key in Development |

Rules:

- Name them the way the team already talks: `Development`, `Staging`, `Production`. Not `dev2`, `test-env`, `prod-final`.
- `position` orders them in the UI. Development, then Staging, then Production.
- One environment per real place the code runs. If there is no staging host, do not invent one; declare Production and say staging is absent in the brief.
- If `create_environment` is refused for permissions, say so and ask the person to create it. Do not work around it.

## Declaring a key

`create_environment_variable` with the key, a note, and `restricted` where it matters.

```json
{
  "projectId": "<project>",
  "environmentId": "<env>",
  "key": "STRIPE_SECRET_KEY",
  "note": "Stripe secret key, test mode. Dashboard > Developers > API keys. Starts sk_test_. Owner: <person>. Differs per environment.",
  "restricted": true
}
```

The note is the whole value of this feature. It has to answer, for a stranger:

1. **What it is** — the provider and the purpose.
2. **Where to get it** — the exact dashboard path or command.
3. **What it looks like** — prefix or format, so a wrong paste is obvious.
4. **Who owns it** — the person who can fetch it.
5. **Whether it differs per environment** — because test and live keys are not interchangeable.

A note that says "API key" is worse than nothing, because it looks declared.

### Naming

- `SCREAMING_SNAKE_CASE`, matching what the code reads.
- Provider prefix when it helps: `STRIPE_SECRET_KEY`, `RESEND_API_KEY`, `SENTRY_DSN`.
- Public or client-exposed variables follow the framework's convention (`NEXT_PUBLIC_…`, `VITE_…`) and are **not** restricted, because they are shipped to the browser. Do not mark a public value restricted and do not treat one as a secret.
- No environment name inside the key. The environment is the container; `DATABASE_URL` in Staging and in Production are different values of the same key.
- If the code already reads a name, use that exact name. Renaming to be tidy breaks the build.

### Restricted

Set `restricted: true` for anything that grants access: database URLs with credentials, provider secret keys, signing keys, tokens, private webhook secrets. Leave it false for public configuration such as a site URL, a feature flag or a publishable key.

Restricted does not hide the key name. It controls who can reveal the value. Use it honestly; marking everything restricted makes the flag meaningless.

## The request, when something is needed now

This is the thing the person asked about: the agent must be able to say "we need this, right now, and here is what it blocks".

1. Find or create the environment.
2. Declare the key with a full note.
3. Post **one** comment on the milestone that needs it.
4. If the work cannot proceed without the value, set the milestone `blocked` with a `statusNote`, and stop the timer.

Comment format:

```markdown
**Key needed now:** `RESEND_API_KEY` on Staging

- Why: the booking confirmation email cannot be sent without it.
- Where to get it: Resend dashboard > API Keys > Create, sending-only permission.
- Format: starts `re_`. A test key is fine for Staging; Production needs a live key later.
- Owner: @[Name](user:<id>)
- Blocked without it: milestone 2, booking submit, and milestone 4, email confirmation.

The key name is declared in Handoff already. Please set the value in the app, not here.
```

Why one comment and not a message per key: the person reads one list, not five notifications. If more keys appear later, edit the same comment or add one follow-up that names only the new ones.

### If it is needed for production

Say so, and say when. A production key requested after the release is a launch that stops at the last minute.

```markdown
**Production keys needed before go-live (`v1`)**
`STRIPE_SECRET_KEY` (live), `STRIPE_WEBHOOK_SECRET`, `RESEND_API_KEY` (live)
Owner: <person>. Declared in Production; values not set. Release milestone 5 is blocked until they are.
```

### If it is not blocking

Declare it, note it in the milestone's Technical notes under `Keys needed`, and keep building. Do not set `blocked` for a key the current work does not touch, and do not mark it done. A key with no value is a known gap for the release checklist.

## Environment parity

For medium and large projects, the spec carries a matrix:

| Key | Development | Staging | Production | Restricted |
| --- | --- | --- | --- | --- |
| `DATABASE_URL` | local D1 | D1 preview | D1 prod | yes |
| `RESEND_API_KEY` | test | test | live | yes |
| `SITE_URL` | localhost | staging URL | production URL | no |

The matrix is how a reviewer catches the one key that was set in Staging and forgotten in Production. Keep it in the spec, and update it when a key is added.

## Local development

- Commit a `.env.example` with the key names and safe placeholders. Never commit `.env`.
- The example file is the local mirror of what is declared in Handoff. If they drift, the example is wrong.
- A dev server that boots with missing keys should fail loudly with the key name, not silently with an undefined value.
- Do not put a real value in the example file, in a fixture, in a test, or in a screenshot.

## Never

- Put a value in a comment, a document, a status note or a chat message.
- Ask a person to paste a value into the conversation. Ask them to set it in the app.
- Commit, log, screenshot or fixture a real credential.
- Create a key you do not need "just in case". Every key is a liability and a question for the person.
- Mark a public variable restricted to look careful.
- Claim a key is "configured" when only its name exists.

## If a secret leaks

1. Tell the person immediately, in the same turn, and name what leaked and where.
2. Stop using it. Do not test with it again.
3. The value is rotated in the provider by the person. There is no delete tool and no reason to want one.
4. The new value is set in the environment. The note is updated if the format changed.
5. Note the incident in the milestone, and in the release report if it happened near a release.

Rotating at the provider is what makes the old value useless. Removing a comment does not.

## Keys and the Definition of Ready

The sixth readiness check is access. Concretely:

- Every key the milestone touches is declared on the environment it runs in.
- Every blocking key either has a value (the app shows it as set) or has an open request with an owner.
- A milestone needing a value nobody has is **not ready**. Declaring it is not the same as having it.

That distinction is the whole point of this file. The agent's job is to make the need visible early, precisely and with a path to resolution.
