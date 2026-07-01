# Integrations

## Native Agent Skills clients

### Claude Code

- User: `~/.claude/skills/buildcanon/`
- Project: `<project>/.claude/skills/buildcanon/`
- Explicit invocation: `/buildcanon`

### OpenAI Codex

- User: `~/.agents/skills/buildcanon/`
- Project: `<project>/.agents/skills/buildcanon/`
- Explicit invocation: select or mention the skill in the client

## Instruction-file clients

For Cursor, GitHub Copilot, Gemini CLI, and generic agents:

- keep one authoritative BuildCanon folder;
- link to it from the client's repository instruction file;
- avoid pasting the entire skill into multiple files;
- preserve project-specific commands in the project's own instructions;
- ask the agent to load only relevant references.

See the files under [`adapters/`](../adapters/) for examples.

## AGENTS.md versus BuildCanon

Use `AGENTS.md` for stable project facts:

- install, build, test, and launch commands;
- repository conventions;
- package boundaries;
- environment caveats;
- files that must not be changed.

Use BuildCanon for the reusable workflow:

- discovery;
- design;
- architecture;
- implementation discipline;
- debugging;
- audits;
- verification and handoff.
