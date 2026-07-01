# Root-Cause Repair Protocol

## 1. Reproduce

Record:

```text
Environment
Preconditions
Exact steps
Expected behavior
Actual behavior
Frequency
Logs or visible errors
Last known working version
```

Do not repair from a screenshot alone when the repository or runtime can be inspected.

## 2. Trace the transition

Follow the full path:

```text
Input/event
→ handler
→ validation
→ state transition
→ service/API/storage
→ response
→ normalization
→ rendering
→ persistence/restoration
→ cleanup
```

Find the earliest point where actual behavior diverges from expected behavior.

## 3. Form and test hypotheses

For each plausible cause:

- state the evidence supporting it;
- identify the fastest discriminating check;
- run that check;
- discard the hypothesis when evidence contradicts it.

Do not stack speculative patches.

## 4. Repair the owner

Fix the module or contract that owns the incorrect behavior. Avoid UI-level masking of data, state, permissions, or lifecycle defects.

Preserve unrelated behavior. Separate broad cleanup from a focused repair.

## 5. Protect against regression

Use the smallest effective protection:

- unit assertion for pure logic;
- integration test for contracts or persistence;
- end-to-end test for user flows;
- visual regression for rendering;
- repeatable diagnostic script when automation is not practical;
- invariant or runtime assertion for impossible states.

## 6. Verify adjacent scenarios

Check:

- initial, repeated, and restored state;
- fast repeated interaction;
- cancellation and stale response behavior;
- empty, invalid, partial, and large input;
- compact and wide layouts when visual;
- permissions and multiple roles;
- offline, timeout, retry, and partial failure where relevant;
- cleanup after navigation, unmount, close, logout, or replacement.

## Repair report

```markdown
## Root cause
## Earliest incorrect transition
## Why the visible symptom appeared
## Files changed
## Fix
## Regression protection
## Checks and evidence
## Remaining risk
```
