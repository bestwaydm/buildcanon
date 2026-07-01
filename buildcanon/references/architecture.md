# Architecture and Data Contract

## Organize by product responsibility

A useful default is:

```text
src/
  core/          # boot, routing, lifecycle, shared contracts
  features/      # one product capability per folder
  ui/            # design system and shared visual components
  services/      # API, storage, auth, analytics, exports, integrations
  state/         # centralized state/selectors when justified
  admin/         # central management surfaces
  assets/        # versioned static assets
  tests/         # unit, integration, regression, smoke, visual
```

Adapt this to the actual stack. Do not reorganize a coherent repository merely to match the example.

## Boundaries

- Split by responsibility and reason to change, not arbitrary line count.
- Keep business logic out of templates and purely visual components.
- Prevent unrelated UI code from directly accessing storage or APIs.
- Replace duplicate helpers with one tested contract.
- Keep feature-specific logic out of core when a hook, adapter, event, registry, or interface is sufficient.
- Make dependencies explicit and directional.
- Give each feature ownership of UI, state, validation, services, lifecycle, cleanup, tests, and documentation.

## Central management

Centralize changing system concerns:

- brand, themes, tokens, typography, logos, and media;
- navigation, header, sidebar, footer, breadcrumbs, and reusable content;
- localization, labels, messages, direction, formats, and pluralization;
- users, roles, permissions, feature flags, and environment settings;
- SEO, redirects, canonical rules, structured data, and sitemap inclusion;
- analytics, consent, advertisements, integrations, APIs, caching, jobs, backups, and diagnostics.

## Data contract

Every persistent field requires:

```text
default
validation
normalization
serialization
restoration
migration
export/import behavior
versioning
backup/rollback behavior
```

Protect against:

- stale requests;
- duplicate submissions;
- races and out-of-order responses;
- silent overwrite;
- partial writes;
- incompatible schema restoration;
- orphaned files and resources.

## Extension slots

When custom insertion is required, use named and permission-controlled slots rather than arbitrary injection:

```text
head.start head.end body.start body.end
content.before content.after sidebar.before sidebar.after
footer.before footer.after
```

Custom code requires validation, enable/disable, priority, audit history, rollback, and environment restrictions.

## Refactor gate

A large refactor needs:

- current-state map;
- target architecture;
- compatibility strategy;
- incremental migration stages;
- feature flags or rollback point where appropriate;
- regression checks for working flows;
- measurable reason beyond stylistic preference.
