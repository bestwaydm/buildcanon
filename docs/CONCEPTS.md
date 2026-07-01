# Core Concepts

## Operating contract, not mega-prompt

BuildCanon is a reusable procedure with activation metadata, focused references, templates, and helper scripts. It is intentionally split so clients load detail only when needed.

## Evidence-based completion

Agents often confuse code generation with task completion. BuildCanon separates:

- implementation;
- observation;
- automated verification;
- inference;
- blocked or unexecuted checks.

This prevents confident but unsupported release claims.

## One fact, one owner

Duplicate state causes drift. BuildCanon requires one authoritative owner for data, settings, themes, navigation, permissions, reusable content, and persistent facts.

## Earliest incorrect transition

The visible symptom may occur long after the bug. Repair work traces input, state, services, persistence, rendering, and cleanup until it finds the first divergence from expected behavior.

## Smallest complete system

“Smallest” does not mean incomplete. “Complete” does not mean over-engineered. The target is the least structure that fully covers the real flow, states, safety, verification, and extension needs.

## Progressive disclosure

The core skill describes the universal workflow. Detailed design, architecture, security, performance, repair, and quality guidance lives in references loaded only when needed.
