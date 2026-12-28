# Command Idempotency And Failure Replay

Read the selected release's idempotency guide before adding dependencies, schemas, or code.
Resolve exact Maven coordinates, configuration keys, defaults, SQL templates, and API signatures
from that release; this skill owns capability selection, execution boundaries, and verification.

## When To Select Command Idempotency

Use command idempotency at the application boundary when callers, UIs, gateways, or retries can
resubmit a write command and natural uniqueness constraints or optimistic concurrency alone cannot
distinguish a safe replay from a conflicting reuse of the same key.

- Keep consumer-side message deduplication in `Inbox` (`references/outbox-inbox.md`).
- Keep cross-instance mutual exclusion in distributed locks (`references/distributed-locks.md`).
- Consume a caller-fixed command intent key from the boundary (see Architecture Guidance); never
  generate a fresh key inside a submit callback or retry loop.

## Explicit Application-Layer Executor

Prefer the selected release's explicit application-layer `IdempotencyExecutor` inside the use case
so the idempotency scope, key, semantic `CommandFingerprint`, and settlement boundary remain visible
in orchestration code.

- Do not hide idempotency behind opaque transport-only filters that cannot share the local
  transaction or express remote settlement semantics.
- Do not invent a parallel project-local idempotency wrapper or custom record table when the
  selected release already supplies the contract.
- Build `CommandFingerprint` from canonical business inputs rather than transient request metadata,
  and re-verify caller authorization before replaying a stored result.
- Persist only a lightweight JSON result summary for replay; never use Java native serialization.

## Mode A: Local Transactional Writes

Use Mode A when the command writes only to the local database (aggregates, workflow submissions,
or Outbox records):

- Execute inside the active database transaction sharing the exact same transaction connection with
  the business writes.
- Business mutations and `COMPLETED` idempotency settlement must commit together or undergo joint
  rollback together.
- Reusing the same key with a different `CommandFingerprint` must reject with
  `IdempotencyConflictException`; an already `COMPLETED` record returns the persisted lightweight
  JSON summary without re-executing business logic.

## Mode B: External Remote Side-Effect Writes

Use Mode B when the command triggers an external HTTP, RPC, or SDK side effect. **Never wrap
outbound remote calls inside a local database transaction.**

- Claim `IN_PROGRESS` with a fencing token and lease in a short independent transaction. Concurrent
  re-entry while the lease is active rejects with `IdempotencyInProgressException`.
- Execute the remote side effect outside database transactions.
- Settle by fencing token in a second short independent transaction to:
  - `COMPLETED`: persist the lightweight JSON summary for safe replay;
  - `FAILED_RETRYABLE`: only when explicitly confirmed safe to retry, allowing a subsequent attempt
    with the same key;
  - `OUTCOME_UNKNOWN`: default for timeouts, ambiguous 5xx responses, unhandled exceptions, or an
    expired `IN_PROGRESS` lease after a crash.
- **Forbid blind automatic replay** on `OUTCOME_UNKNOWN` (`IdempotencyOutcomeUnknownException`).
- Attach an optional `IdempotencyReconciler` when the target system provides durable queryable
  evidence. Run reconciliation outside database transactions to classify the external state as
  confirmed completed, confirmed not executed, or still unknown before deciding on replay.

## Schema Ownership And Retention

JFoundry does not auto-create database tables by default. Copy the selected release's SQL template
for the project's database product into the application's migration tool (such as Flyway or
Liquibase), preserving the composite unique constraint on `(scope, idempotency_key)`. Keep any
configured table prefix aligned between the migration and runtime configuration instead of assuming
arbitrary full table-name overrides.

Active JDBC stores run read-only startup schema verification by default (requiring no DDL
privileges) and block startup when required tables or constraints are missing. Adopt the selected
release's optional framework schema migrator only when explicitly authorized for framework-owned
tables; business tables always remain owned by application migrations.

Schedule expired-record cleanup through the selected release's purge entrypoint from an application
cleanup job. Only expired `COMPLETED` and `FAILED_RETRYABLE` rows are eligible for purge;
`IN_PROGRESS` and `OUTCOME_UNKNOWN` rows are never purged automatically.

## Runtime Selection, Startup Validation, And Problem Details

Verify the selected release supports the target runtime, persistence adapter, and database product
together:

- Spring Boot supports JPA, MyBatis-Plus, or a custom `IdempotencyStore`;
- Quarkus and Helidon MP provide JPA runtime assemblies (Helidon MP JPA with JTA is JVM-verified;
  do not claim native JTA support without matching native verification).
- Do not infer support across runtimes or copy another runtime's assembly.

Spring Boot, Quarkus, and Helidon MP all validate idempotency configuration fail-fast at startup:
invalid values and unknown or flattened keys under the idempotency configuration namespace fail
startup instead of falling back to defaults.

When the matching runtime web module is enabled, rely on the selected release's built-in RFC 9457
Problem Details `409` mappings for `IdempotencyConflictException`, `IdempotencyInProgressException`,
and `IdempotencyOutcomeUnknownException` instead of adding custom controller advice.

## Verification

- Mode A: prove shared transaction connection, joint rollback on business failure, idempotent
  replay of the stored summary, and fingerprint conflict rejection on the selected database product.
- Mode B: prove no local transaction stays open during the remote call, active-lease rejection,
  `OUTCOME_UNKNOWN` non-replay, explicit `FAILED_RETRYABLE` retry, and optional
  `IdempotencyReconciler` transitions.
- Runtime: prove fail-fast startup rejection of invalid, unknown, or flattened configuration keys,
  and verify the `409` Problem Details responses when the runtime web module is enabled.
