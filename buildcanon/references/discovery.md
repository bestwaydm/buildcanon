# Discovery Protocol

Use this reference for new repositories, major features, migrations, redesigns, or unclear failures.

## Product map

Capture:

- product purpose and primary user journey;
- users, roles, permissions, devices, locales, scripts, and accessibility needs;
- included pages, states, integrations, and deployment surfaces;
- measurable success condition;
- behavior that must remain unchanged.

## Technical map

Inspect:

- repository root and nested agent instruction files;
- package manifests, lock files, language and runtime versions;
- boot sequence, routes, commands, jobs, workers, and entry points;
- feature ownership and shared modules;
- state stores, selectors, events, caches, persistence, and migrations;
- API clients, server routes, schemas, authentication, authorization, uploads, and third-party integrations;
- design tokens, components, assets, localization, SEO, analytics, consent, and admin surfaces;
- build, test, lint, type-check, formatting, preview, deployment, backup, and rollback commands;
- recent diffs, changelog, known issues, logs, and failure reports.

## Question gate

Ask only unknowns that alter the solution. Prefer grouped questions about:

1. Purpose and success condition.
2. Prototype, production change, repair, or long-term system.
3. Included flows, users, devices, and integrations.
4. Behavior that must remain unchanged.
5. Visual character and references.
6. Color, typography, scripts, and localization.
7. Allowed dependencies, administration, deployment, security, SEO, and performance.
8. Verification environment, credentials, fixtures, and acceptance criteria.

Do not ask the user to repeat information already visible in the repository or conversation.

## Discovery output

```markdown
# Discovery Brief

## Outcome
## Primary user flow
## Current architecture
## Owning modules
## Data and state
## Constraints
## Risks
## Assumptions
## Acceptance criteria
## Verification plan
```
