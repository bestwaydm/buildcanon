# Cursor Adapter

Cursor support for repository rules differs from native Agent Skills clients. Use BuildCanon as a checked-in rule source rather than assuming native skill discovery.

Recommended approach:

1. Copy `buildcanon/SKILL.md` and only the references you need into the repository documentation.
2. Add a small Cursor rule that tells the agent to read BuildCanon for multi-file product engineering, debugging, design, audit, and release work.
3. Keep project-specific commands and conventions in the project's own rules.

Do not duplicate the full skill into several rule files. Maintain one source and link to it.
