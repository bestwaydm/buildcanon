# GitHub Copilot Adapter

Repository-level Copilot instructions should stay concise and project-specific. Add a reference such as:

```markdown
For substantial features, redesigns, debugging, security/performance audits, and releases, follow the BuildCanon workflow in `docs/buildcanon/SKILL.md`. Report executed and unexecuted checks separately.
```

Copy the `buildcanon/` folder into a stable repository path such as `docs/buildcanon/` and commit it.

Do not paste the entire skill into `.github/copilot-instructions.md`; keep the instruction file small and link to the authoritative copy.
