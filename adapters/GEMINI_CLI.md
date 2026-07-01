# Gemini CLI Adapter

For Gemini CLI or another Markdown-instruction agent:

1. Keep the portable `buildcanon/` directory in the repository.
2. Reference `buildcanon/SKILL.md` from the project's primary agent instruction file.
3. Ask the agent to load only the relevant references for the current task.
4. Keep project facts, commands, and environment details separate from the reusable BuildCanon workflow.

This preserves progressive disclosure even when the client does not implement Agent Skills natively.
