# Example: Root-Cause Report

## Expected behavior

Changing a cabinet material updates the preview immediately and remains after refresh.

## Actual behavior

The preview updates once, but refresh restores the previous material.

## Root cause

The editor updated local preview state while persistence serialized a separate stale catalog object.

## Earliest incorrect transition

`applyMaterial()` mutated preview state without dispatching the authoritative catalog update.

## Repair

- Routed material changes through the catalog command.
- Derived preview material from authoritative catalog state.
- Removed the duplicate preview-only field.
- Added schema restoration coverage.

## Regression protection

An integration test changes material, serializes the project, restores it, and asserts the same material ID and rendered texture source.

## Evidence

| Check | Status | Evidence |
|---|---|---|
| Integration test | Passed | New save/restore test passes |
| Existing editor tests | Passed | 74 tests pass |
| Refresh flow | Observed | Material remains after reload |
| Performance | Passed | No additional texture allocations after 20 changes |
