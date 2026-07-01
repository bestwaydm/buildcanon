# GitHub Setup

Before publishing, replace every `bestwaydm` placeholder with your actual GitHub username.

## Repository name

```text
buildcanon
```

## Description

```text
Product Engineering Standard for AI coding agents — discovery, design, architecture, debugging, security, performance, and evidence-based release.
```

## Suggested topics

```text
ai-agents
agent-skills
coding-agents
product-engineering
software-engineering
claude-code
openai-codex
cursor
copilot
prompt-engineering
developer-tools
ux-design
security
testing
```

## Social preview

Upload:

```text
assets/brand/buildcanon-social-card.png
```

GitHub path:

```text
Settings → General → Social preview → Edit
```

## Pages

The repository includes a zero-build landing page and a deployment workflow.

Enable:

```text
Settings → Pages → Build and deployment → Source → GitHub Actions
```

## Recommended repository settings

- Enable Issues and Discussions.
- Enable private vulnerability reporting for a public repository.
- Enable Dependabot alerts and security updates.
- Protect the default branch.
- Require the `Validate` workflow before merge.
- Require pull-request review for changes to `buildcanon/SKILL.md` and security policy.
- Disable force pushes and branch deletion on the default branch.

## First release

1. Run `python scripts/validate.py`.
2. Run `python scripts/package.py`.
3. Update `CHANGELOG.md`.
4. Create tag `v1.0.0`.
5. Create a GitHub release using the copy in `docs/LAUNCH_KIT.md`.
6. Attach `dist/buildcanon-skill-v1.0.0.zip`.
