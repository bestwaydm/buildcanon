# Quality Gates

Select relevant gates. Do not claim irrelevant checks were required or unexecuted checks passed.

## Functional

- Primary journey works from entry to completion.
- Adjacent and previously working flows remain intact.
- Validation appears near the affected control.
- Destructive actions have confirmation and recovery where practical.
- Failure and retry behavior are explicit.

## Architecture

- Ownership remains clear.
- No duplicate source of truth was introduced.
- Contracts, lifecycle, and cleanup are explicit.
- Persistent changes include migration and rollback behavior.
- Dependencies have a documented reason and removal path.

## Interface

- Compact, intermediate, and wide layouts are verified.
- Keyboard, pointer, and touch interactions work.
- Focus is visible and ordered.
- Labels, names, landmarks, headings, contrast, overflow, and reduced motion are checked.
- Loading, empty, partial, error, success, selected, disabled, and destructive states are covered when relevant.

## Data and persistence

- Save, restore, refresh, import, export, and migration are verified.
- Stale work, duplicate submission, races, and silent overwrite are handled.
- Invalid or incompatible data fails safely.

## Security and reliability

- Permissions are enforced server-side.
- Inputs, outputs, secrets, uploads, third-party code, logs, and privacy are checked.
- Timeouts, retries, idempotency, backups, health, and diagnostics are appropriate.

## Performance

- Relevant budgets are defined.
- Measurements are compared before and after.
- No unexplained memory, resource, request, render, or long-task regression exists.

## Public product

- Title, description, canonical, social metadata, links, media alternatives, and heading hierarchy are useful.
- Structured data matches visible content.
- Crawl and index rules exclude private or administrative surfaces.
- Initial rendering is fast and layout is stable.

## Delivery

- Syntax, formatting, types, lint, build, and relevant tests are reported accurately.
- Console, network, server, and job logs contain no new unexplained errors.
- Documentation, changelog, version, migration, and rollback notes are updated.
