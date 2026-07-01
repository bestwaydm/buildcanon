<p align="center">
  <img src="assets/brand/buildcanon-cover.png" alt="BuildCanon — The Product Engineering Standard for AI Agents" width="100%">
</p>

<p align="center">
  <strong>Turn AI coding agents into disciplined product-engineering partners.</strong><br>
  An evidence-driven Agent Skill for discovery, design, architecture, implementation, root-cause repair, security, performance, and release verification.
</p>

<p align="center">
  <img alt="Version" src="https://img.shields.io/badge/version-1.0.0-B7FF3C?style=flat-square&labelColor=101216">
  <img alt="Agent Skills" src="https://img.shields.io/badge/Agent%20Skills-compatible-B7FF3C?style=flat-square&labelColor=101216">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-F6F7F2?style=flat-square&labelColor=101216">
  <img alt="Zero runtime dependencies" src="https://img.shields.io/badge/runtime%20dependencies-zero-F6F7F2?style=flat-square&labelColor=101216">
</p>

## Why BuildCanon

Most coding-agent failures are not caused by weak code generation. They come from weak operating discipline: editing before inspecting, vague design direction, duplicate state, symptom-level fixes, missing edge states, unverified claims, and releases without evidence.

**BuildCanon** is a reusable operating contract that gives coding agents a production-minded workflow without forcing a framework, language, platform, locale, or vendor.

It helps an agent answer five questions before it changes a project:

1. What is the real user goal?
2. Which module owns the behavior?
3. What must remain unchanged?
4. What risks can this change introduce?
5. What evidence will prove the work is complete?

## What it covers

| Area | BuildCanon behavior |
|---|---|
| Discovery | Inspects the real project, user flow, stack, routes, state, persistence, integrations, and deployment before editing. |
| Product design | Defines direction, hierarchy, states, responsive behavior, accessibility, color, typography, and anti-patterns before visual implementation. |
| Architecture | Protects module ownership, authoritative state, contracts, lifecycle cleanup, and maintainable file boundaries. |
| Implementation | Builds the smallest complete system with explicit states and reusable components. |
| Debugging | Traces the earliest incorrect transition and repairs the owning layer instead of masking symptoms. |
| Security and performance | Treats trust boundaries, validation, secrets, uploads, cleanup, rendering cost, and measurable budgets as requirements. |
| Release | Requires relevant checks and an evidence-based handoff. No unverified completion claims. |

## Personalize before publishing

Replace the GitHub username placeholder in one command:

```bash
python scripts/configure.py --github-user YOUR_GITHUB_USERNAME
```

Then run validation again.

## Install

### One command

```bash
python scripts/install.py --target codex-user
```

Available targets:

```text
claude-user      ~/.claude/skills/buildcanon
claude-project   ./.claude/skills/buildcanon
codex-user       ~/.agents/skills/buildcanon
codex-project    ./.agents/skills/buildcanon
generic          a path supplied with --path
```

Windows PowerShell:

```powershell
.\install.ps1 -Target codex-user
```

macOS or Linux:

```bash
./install.sh codex-user
```

Preview without changing files:

```bash
python scripts/install.py --target codex-project --dry-run
```

## Use

Invoke BuildCanon explicitly when your client supports Agent Skills:

```text
Use BuildCanon to inspect this repository and plan the smallest safe implementation.
```

```text
Use BuildCanon in root-cause repair mode. Reproduce the failure, trace the first incorrect transition, fix the owning layer, and report verification evidence.
```

```text
Use BuildCanon to perform a pre-release audit. Fix safe issues and state exactly what was not verified.
```

BuildCanon can also activate automatically when a task matches the scope declared in [`SKILL.md`](buildcanon/SKILL.md).

## Operating modes

| Mode | Best for |
|---|---|
| Discover | New repositories, unclear requirements, inherited codebases, migrations. |
| Design | New interfaces, redesigns, visual systems, responsive and accessible UI. |
| Architect | Features that affect data ownership, modules, persistence, integrations, or long-term maintainability. |
| Build | Approved features and interfaces that are ready for implementation. |
| Repair | Bugs, regressions, broken persistence, rendering issues, race conditions, and performance defects. |
| Audit | Security, reliability, accessibility, performance, SEO, and release readiness. |
| Release | Final verification, changelog, migration notes, rollback, and handoff. |

## The BuildCanon loop

<p align="center">
  <img src="assets/diagrams/buildcanon-loop.png" alt="The BuildCanon engineering loop" width="900">
</p>

```text
Inspect → Frame → Decide → Build → Verify → Explain
```

The loop is intentionally evidence-driven. A task is not complete because code was written; it is complete when the requested behavior works in the real flow and the relevant checks support that claim.

## Repository map

```text
buildcanon/
├── buildcanon/                # Portable Agent Skill package
│   ├── SKILL.md               # Core workflow and activation contract
│   ├── references/            # Detailed guidance loaded on demand
│   ├── assets/                # Reusable engineering templates
│   └── scripts/               # Skill-local helper scripts
├── adapters/                  # Tool-specific integration notes
├── docs/                      # Human documentation and launch kit
├── examples/                  # Complete example outputs
├── website/                   # Zero-build GitHub Pages landing page
├── scripts/                   # Installer, validator, and packager
├── .github/                   # CI, issue forms, PR template, Dependabot
└── assets/                    # Brand, cover, diagrams, and preview images
```

## Design principles

- **Evidence over confidence.** Report what was executed, not what probably works.
- **Root cause over patches.** Repair the earliest incorrect transition.
- **One fact, one owner.** Avoid duplicate state and silent divergence.
- **Progressive disclosure.** Keep the core skill focused; load detailed references only when needed.
- **Smallest complete system.** Avoid both under-building and architectural theater.
- **Portable by default.** No framework, country, language, script direction, or deployment model is assumed.
- **Human control.** Destructive, security-sensitive, and irreversible actions remain explicit.

## Compatibility

BuildCanon follows the open Agent Skills structure and includes practical adapters for:

- Claude Code
- OpenAI Codex CLI, IDE extension, and app
- Cursor project rules
- GitHub Copilot repository instructions
- Gemini CLI project instructions
- Generic agents that can load Markdown operating guidance

See [`docs/INTEGRATIONS.md`](docs/INTEGRATIONS.md) for exact paths and limitations.

## Validate and package

```bash
python scripts/validate.py
python scripts/package.py
```

Validation checks the skill metadata, naming, file references, local Markdown links, required community files, executable scripts, and progressive-disclosure limits.

The packager creates a clean installable archive under `dist/`.

## Landing page preview

<p align="center">
  <img src="assets/screenshots/landing-preview.png" alt="BuildCanon GitHub Pages landing page preview" width="100%">
</p>

The static site under `website/` requires no build step and is ready for GitHub Pages.

## Documentation

- [Getting started](docs/GETTING_STARTED.md)
- [Core concepts](docs/CONCEPTS.md)
- [Integrations](docs/INTEGRATIONS.md)
- [Customization](docs/CUSTOMIZATION.md)
- [GitHub setup](docs/GITHUB_SETUP.md)
- [Launch kit](docs/LAUNCH_KIT.md)
- [FAQ](docs/FAQ.md)
- [Roadmap](ROADMAP.md)

## Contributing

Contributions are welcome when they make BuildCanon clearer, safer, more portable, or more measurable. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) before opening a pull request.

Please do not add framework-specific mandates to the universal core. Put specialized guidance in a focused reference or adapter.

## Security

BuildCanon is instruction software. A malicious or careless skill can still influence an agent to run unsafe actions. Review changes before installation, keep permissions narrow, and report vulnerabilities through the process in [`SECURITY.md`](SECURITY.md).

## License

MIT License. See [`LICENSE`](LICENSE).

---

<p align="center">
  <strong>Build deliberately. Repair at the source. Release with evidence.</strong>
</p>
