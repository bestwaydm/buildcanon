# Customization

## Safe extension pattern

Add focused references instead of growing `SKILL.md` indefinitely:

```text
buildcanon/references/
  mobile.md
  three-dimensional-rendering.md
  regulated-data.md
  organization-release-policy.md
```

Link each new reference directly from `SKILL.md` only when agents need a clear activation path.

## Keep universal and local policy separate

Universal core:

- evidence rules;
- root-cause repair;
- ownership;
- progressive disclosure;
- design, accessibility, security, performance, and release gates.

Project policy:

- stack commands;
- naming conventions;
- exact directories;
- deployment credentials and environments;
- business rules;
- approved libraries and services.

## Versioning

Use semantic versioning:

- patch: wording, examples, or validation fixes that do not change expected behavior;
- minor: backward-compatible new references, modes, templates, or installer features;
- major: changed core rules, activation scope, metadata, or behavior that may alter agent decisions.

Update `CHANGELOG.md` and the `metadata.version` field together.
