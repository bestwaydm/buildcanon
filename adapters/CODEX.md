# OpenAI Codex Adapter

## User-level install

```bash
python scripts/install.py --target codex-user
```

This installs BuildCanon at:

```text
~/.agents/skills/buildcanon/
```

## Project-level install

Run from the target repository:

```bash
python /path/to/buildcanon/scripts/install.py --target codex-project
```

This installs at:

```text
<project>/.agents/skills/buildcanon/
```

Invoke explicitly from a Codex prompt by mentioning BuildCanon or selecting it from the skills interface. Codex can also match it automatically from the `description` metadata.

For permanent repository facts and commands, keep a concise `AGENTS.md`. Use BuildCanon for the reusable procedure.
