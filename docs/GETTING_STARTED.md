# Getting Started

## 1. Choose scope

Install BuildCanon globally when you want the workflow available in every repository. Install it inside a project when the team should version and review it with the codebase.

## 2. Validate the repository

```bash
python scripts/validate.py
```

## 3. Install

```bash
python scripts/install.py --target codex-user
```

or:

```bash
python scripts/install.py --target claude-user
```

## 4. Start with a bounded request

```text
Use BuildCanon to inspect the repository. Do not edit yet. Map the primary user flow, owning modules, state, risks, and the checks needed to prove the requested change.
```

Then continue:

```text
Implement the approved plan. Preserve unrelated behavior. Run relevant checks and use exact evidence labels in the handoff.
```

## 5. Use a focused mode

```text
Use BuildCanon in Design mode for this dashboard redesign.
```

```text
Use BuildCanon in Repair mode for this persistence regression.
```

```text
Use BuildCanon in Audit mode and rank security and performance findings by severity and user impact.
```

## 6. Customize carefully

Place organization or project-specific policy in a new focused reference. Avoid changing universal rules unless the rule truly applies across stacks and product types.
