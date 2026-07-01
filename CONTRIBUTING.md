# Contributing to BuildCanon

Thank you for helping improve BuildCanon.

## Before opening an issue

- Search existing issues.
- Confirm the problem applies to the reusable workflow rather than one private project.
- Include the client, version, install scope, expected behavior, actual behavior, and a minimal example.

## Contribution principles

- Keep the universal core stack- and vendor-neutral.
- Put specialized material in focused references or adapters.
- Prefer measurable rules over vague advice.
- Do not add claims that were not tested.
- Preserve progressive disclosure; keep `SKILL.md` under 500 lines.
- Avoid instructions that encourage broad permissions, unsafe commands, or hidden destructive actions.
- Keep examples free from secrets, personal data, fake endorsements, and invented adoption numbers.

## Development workflow

```bash
python scripts/validate.py
python scripts/package.py
```

For website changes, open `website/index.html` locally and verify compact and wide layouts.

## Pull requests

A pull request should state:

- problem and user impact;
- files and behavior changed;
- why the owning layer is correct;
- compatibility impact;
- checks executed and results;
- checks not executed;
- migration or rollback notes.

Use the pull-request template.

## Versioning

BuildCanon follows semantic versioning. Update `CHANGELOG.md` for user-visible changes.
