# Repository Instructions

## Purpose

This repository publishes BuildCanon, a portable product-engineering Agent Skill.

## Working agreements

- Keep `buildcanon/SKILL.md` under 500 lines.
- Preserve standards-compliant frontmatter and the directory name `buildcanon`.
- Put detailed material in one-level-deep files under `buildcanon/references/`.
- Keep installer and validator scripts dependency-free.
- Do not introduce fake compatibility, adoption, benchmark, or security claims.
- Update `CHANGELOG.md` for user-visible behavior changes.
- Run `python scripts/validate.py` before handoff.
- Run `python scripts/package.py` when release packaging changes.
- Report checks as passed, failed, blocked, not run, observed, or inferred.
