# Workflow engine adoption

Read the selected release's workflow guide. Verify the runtime, persistence adapter and database
product together. Check migration, row locking and pagination support. Verify the transaction
connection is shared with local business writes and prove joint rollback. Resolve actual coordinates, properties, schemas and APIs from that release.
Preserve the architecture handoff's business boundary. Translate a frozen plan in an adapter and
register handlers using stable identifiers. Keep inputs and shared outputs explicitly encoded.
Confirm old persisted identifiers can still be read during the transition.

Verify startup configuration validation on the selected runtime (Spring Boot, Quarkus, or Helidon MP).
All three runtimes validate workflow configuration fail-fast at startup: invalid values (such as a
non-positive lease, invalid worker capacity or polling interval, or a malformed table prefix) and
unknown or flattened keys under the workflow configuration namespace must fail startup rather than
silently falling back to defaults. Keep database migrations and any configured table prefix aligned.
Active JDBC workflow stores also run read-only startup schema verification before worker polling
begins (requiring no DDL privileges): missing required tables or constraints fail startup, while
missing recommended task indexes emit a persistent warning (or fail startup in strict mode) until
remediated through application incremental migrations or the selected release's optional online
framework schema migrator.

Use a shared local transaction only for work that can commit with settlement on the same resource.
Keep external work outside that transaction. Check current execution authority at the point of effect.
A lost lease or checkpoint alone cannot settle an unknown outcome. Reconcile against durable target
evidence before replay. Use reliable messaging when delivery must survive commit and process loss.
It does not prove an arbitrary remote effect happened once.

Avoid per-stage or per-task N+1 SQL writes when materializing or updating workflow plans and
business metadata. Prefer read-side localization for static stage/task labels, or persist dynamic
labels and child rows in bounded batch statements (one batch per table) rather than single-row
`UPDATE` loops inside the submission transaction. Carry stable immutable context in workflow inputs
and cache rarely changing read-only catalog metadata inside secondary lookup adapters rather than
reloading static configuration rows on every task, and avoid splitting consecutive local writes into
extra workflow steps or standalone transactions that amplify commit fsyncs under strict durability.
Keep business bindings, audit records, and
read-model queries in business-owned projection tables and access engine state through the selected
release's workflow facade rather than adding business columns to or writing direct SQL against
framework workflow tables. When an application runs multiple asynchronous external-task pollers
alongside the workflow engine, configure a multi-threaded or dedicated scheduler rather than
sharing a single-threaded default scheduler so one polling batch does not starve another. Pair
workflow persistence and background task execution with datasource-level SQL observation or
framework tracing so batch regressions, full-table scans, and background worker stalls remain
visible in distributed traces.

Test startup rejection of invalid, unknown, or flattened workflow configuration keys, joint rollback,
delayed or duplicate signals, stale execution, recovery with committed work, and an engine substitute
through the business port. Exercise the selected deployment mode. Use a native executable to
substantiate a native compatibility claim.
