# Security, Reliability, and Performance

## Security review

Inspect relevant trust boundaries:

- authentication and session lifecycle;
- authorization at server and data layers;
- input validation and context-correct output escaping;
- state-changing request protection and CSRF where applicable;
- prepared database operations;
- upload MIME, extension, size, filename, path, storage, scanning, and execution safety;
- secret storage, environment separation, browser exposure, and log redaction;
- third-party scripts, consent, privacy, integrity, and failure isolation;
- dependency provenance, update strategy, and removal plan;
- audit logs, backups, recovery, and security reporting.

Do not treat hidden controls as permission enforcement.

## Reliability review

Inspect:

- timeouts, retries, backoff, circuit breaking, and failure isolation;
- idempotency and duplicate-request handling;
- partial failure and transaction boundaries;
- health checks, diagnostics, and actionable logs;
- recovery after restart, refresh, reconnect, or interrupted migration;
- cleanup and resource ownership;
- fallback and degraded behavior.

## Performance budget

Define measurable targets appropriate to the product:

```text
initial load and interaction readiness
bundle and media size
request count and payload size
render and update cost
memory and resource growth
long tasks and input latency
layout shift and visual stability
error and timeout rate
```

## Optimization rules

- Measure before and after.
- Prefer the smallest technology that meets the requirement.
- Avoid heavy rebuilds in pointer, scroll, resize, animation, or render loops.
- Separate state mutation, computation, resource rebuild, and frame drawing.
- Cancel obsolete async work.
- Dispose unused subscriptions, workers, sockets, files, URLs, textures, geometries, and contexts.
- Use caching, batching, pooling, lazy loading, virtualization, and partial updates only when measurable and correct.
- Document any accepted performance tradeoff.

## Finding format

```markdown
### [Severity] Finding title

- Impact:
- Evidence:
- Affected files or flow:
- Root cause:
- Recommended repair:
- Acceptance criteria:
- Regression check:
```
