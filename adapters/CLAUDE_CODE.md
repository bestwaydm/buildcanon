# Claude Code Adapter

## User-level install

```bash
python scripts/install.py --target claude-user
```

This installs BuildCanon at:

```text
~/.claude/skills/buildcanon/
```

Invoke with:

```text
/buildcanon inspect this repository and propose the smallest safe plan
```

Claude Code may also activate the skill automatically when the task matches its description.

## Project-level install

```bash
python scripts/install.py --target claude-project
```

This installs at:

```text
<project>/.claude/skills/buildcanon/
```

Commit the folder when the team should share the same workflow.
