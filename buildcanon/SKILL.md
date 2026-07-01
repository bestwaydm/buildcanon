---
name: buildcanon
description: Product-engineering operating system for AI coding agents. Use for repository discovery, product design, architecture, implementation, root-cause debugging, security and performance audits, accessibility, SEO, migrations, release verification, or any multi-file software task that needs disciplined planning and evidence. Do not use for tiny isolated edits where the full workflow adds no value.
license: MIT
compatibility: Works with Agent Skills clients and Markdown-capable coding agents. Optional helper scripts require Python 3.10+.
metadata:
  author: Mohammad Kher
  version: "1.0.0"
  project: buildcanon
---

# BuildCanon

BuildCanon is a production-minded operating contract for agents that design, build, repair, secure, optimize, and release software products.

The goal is not maximum code. The goal is the smallest complete system that is understandable, visually deliberate, secure, fast, testable, centrally manageable, and safe to extend.

## Activation boundary

Use BuildCanon when work affects one or more of the following:

- a real user journey, multiple files, or shared behavior;
- product or interface design;
- architecture, state, persistence, data contracts, integrations, or deployment;
- debugging where the visible symptom may not be the root cause;
- accessibility, security, performance, SEO, migration, release, or rollback;
- a repository that must be inspected before safe changes can be made.

Do not force the full workflow onto a spelling fix, a clearly isolated text change, or another trivial task with no meaningful risk. Apply only the relevant gates.

## Non-negotiable rules

1. Inspect the real project and user flow before editing.
2. Ask only questions that materially change the result.
3. Define design direction before major visual implementation.
4. Keep routing, state, business logic, API access, rendering, persistence, and styling in appropriate boundaries.
5. Maintain one authoritative source for each fact.
6. Prefer reusable contracts and systems over page-specific patches.
7. Preserve working behavior unless replacement is required and verified.
8. Treat accessibility, security, performance, responsive behavior, and failure states as implementation requirements.
9. Fix root causes and add regression protection.
10. Never claim completion without evidence from relevant checks.

## Select the operating mode

Choose the smallest mode that safely covers the task:

- **Discover** — understand a new or unclear repository.
- **Design** — define product and visual direction before UI work.
- **Architect** — resolve ownership, contracts, boundaries, persistence, and change strategy.
- **Build** — implement approved behavior with complete states.
- **Repair** — reproduce, trace, repair, and protect against regression.
- **Audit** — evaluate security, performance, accessibility, SEO, reliability, or release readiness.
- **Release** — verify, document, package, migrate, and hand off.

A task may move through several modes. Do not perform every mode mechanically.

## Core workflow

### 1. Inspect

Before a major change, map:

```text
Goal → User flow → Owning modules → Data/state → Risks → Verification
```

Inspect the relevant project files, routes, entry points, assets, build commands, tests, deployment, shared components, state ownership, persistence, APIs, authentication, uploads, caching, jobs, logs, agent instructions, design records, and recent changes.

Read [references/discovery.md](references/discovery.md) for the full inspection protocol.

### 2. Frame

State:

- the requested outcome;
- the real success condition;
- what must remain unchanged;
- assumptions and unresolved risks;
- the smallest safe scope;
- the evidence required at the end.

Ask no more than eight concise questions at once, and only when answers materially change the implementation. When safe defaults exist, proceed and record them.

### 3. Decide

Before implementation, decide the owning layer and design direction.

For UI work, define hierarchy, navigation, density, color, typography, responsive behavior, interaction states, accessibility, imagery, motion, and anti-patterns. See [references/design.md](references/design.md).

For system work, define module ownership, contracts, state, persistence, migrations, compatibility, cleanup, tests, and rollback. See [references/architecture.md](references/architecture.md).

### 4. Build or repair

Implement the smallest complete change in the owning layer.

For new behavior:

- preserve established project conventions when coherent;
- create explicit contracts and lifecycle ownership;
- implement default, loading, empty, partial, offline, error, success, disabled, and destructive states when relevant;
- keep business rules out of purely visual components;
- avoid new dependencies unless their benefit exceeds bundle, security, compatibility, maintenance, and removal costs.

For failures:

1. Reproduce the exact problem.
2. Record expected and actual behavior.
3. Trace events, state, data, rendering, persistence, async work, and cleanup.
4. Find the earliest incorrect transition or assumption.
5. Repair the owning layer.
6. Test adjacent scenarios and previously working flows.
7. Add regression protection or a repeatable verification.

Read [references/repair.md](references/repair.md) before a non-trivial debugging task.

### 5. Verify

Run only checks relevant to the change, but do not skip relevant categories:

- syntax, formatting, types, lint, build, unit, integration, end-to-end, smoke, and visual checks;
- compact, intermediate, and wide layouts;
- keyboard, pointer, touch, focus, labels, contrast, overflow, screen-reader semantics, and reduced motion;
- loading, empty, error, success, disabled, offline, and destructive states;
- save, restore, refresh, migration, import/export, and rollback;
- server-side permissions, validation, escaping, secrets, uploads, and trust boundaries;
- console, network, server, worker, and job logs;
- performance measurements before and after when performance is affected;
- title, description, canonical, structured data, crawl rules, and private no-index behavior for public products.

Never convert an unexecuted check into a passing claim.

Use [references/quality-gates.md](references/quality-gates.md) and [assets/verification-matrix.md](assets/verification-matrix.md).

### 6. Explain

Final handoff must include:

```text
Files changed
Behavior implemented
Architecture and design decisions
Design or engineering sources selected and why
Checks executed and results
Checks not executed and why
Intentional exclusions
Remaining risks
Migration or rollback notes
```

Use [assets/handoff.md](assets/handoff.md) as the default structure.

## Evidence vocabulary

Use exact status labels:

- **Passed** — the check was executed and met its acceptance criteria.
- **Failed** — the check was executed and did not meet criteria.
- **Blocked** — the check could not run because a required dependency, credential, service, environment, or artifact was unavailable.
- **Not run** — the check was intentionally not executed; state why.
- **Observed** — a behavior was manually seen but not covered by an automated assertion.
- **Inferred** — a conclusion follows from code or configuration but was not executed. Keep inference distinct from evidence.

## Mandatory ownership principles

- One authoritative state for each fact.
- One clear owner for each capability.
- Explicit input, output, error, and lifecycle contracts.
- Versioned persistent schemas with defaults, validation, normalization, serialization, restoration, migration, and rollback.
- Cleanup for listeners, timers, observers, workers, subscriptions, temporary files, object URLs, sockets, and GPU resources.
- Server-side permission enforcement even when UI controls are hidden.
- No silent overwrite, duplicate submission, stale request, or race-condition acceptance.

## Security and performance gate

When the task touches trust boundaries or runtime cost, read [references/security-performance.md](references/security-performance.md).

At minimum, inspect relevant authentication, authorization, validation, escaping, CSRF, uploads, secrets, third-party code, privacy, retries, timeouts, idempotency, caching, assets, requests, render/update cost, memory, long tasks, and cleanup.

## Design-intelligence gate

Use the existing coherent design system first. For a new system, research deliberately and choose at most one primary visual component system.

BuildCanon may use design-intelligence sources such as UI UX Pro Max, platform guidance, or a project-specific design system. These improve decisions; they do not excuse copying a generic trend or installing unnecessary runtime dependencies.

Never begin a large visual build with an undefined palette, undefined typography, or the direction “make it modern.”

## Change-control gate

Do not rewrite unrelated systems during a focused repair. A broad refactor requires:

- a separate plan;
- compatibility and migration strategy;
- a rollback point;
- explicit acceptance criteria;
- verification that previously working behavior remains intact.

## Completion gate

Before claiming completion, confirm the relevant items in [assets/definition-of-done.md](assets/definition-of-done.md).

If the environment prevents complete verification, finish the safe implementation, report the exact limitation, and provide the shortest reproducible command or step needed to finish verification.
