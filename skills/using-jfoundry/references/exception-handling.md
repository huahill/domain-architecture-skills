# Exception Handling Guidance

Use the selected JFoundry release's domain and application failure model. Do not introduce a generic business-exception hierarchy.

## Exception And Problem Contract Preflight

Before adding or restructuring failure behavior, inventory and decide:

1. expected domain rule failures and lifecycle-state failures;
2. application invalid input, absence, conflict, idempotency, and optimistic-concurrency outcomes;
3. outbound technical access failures versus expected remote business results, including remotes that answer transport success with a business-failure envelope carrying a machine-readable code;
4. for each remote business-rejection code: where the raw code is normalized, where its per-endpoint meaning is mapped, and which rejections are deterministic and therefore not retryable;
5. stable retry semantics and where retryability is interpreted;
6. client-visible problem types, statuses, details, and extensions;
7. whether the selected JFoundry runtime already maps those failures through `ProblemDetailsExceptionHandler` and `ProblemMapper`;
8. where translated technical failures will be observed: HTTP exception handler, task/worker result, polling/reconcile loop, or log-and-continue. Preserving a cause is not the same as emitting a diagnostic log.

A project-specific exception may add stable business vocabulary only when it extends `DomainException` or `ApplicationException` from the selected release. Do not create a parallel business-exception hierarchy around `RuntimeException`. If jFoundry and a runtime framework already express an outcome, use that outcome unless the subtype adds a stable domain name.

## Source Of Truth

Verify exception types, persistence translation, and runtime web mapping against the selected release's API and runtime documentation. Do not infer exact exception classes, packages, or mappings from a different release.

## Choosing An Exception

| Exception | Owner and meaning | Example choice |
|---|---|---|
| Domain rule failure | Domain model or domain service: a business rule cannot be satisfied | Reject an operation because a quota or limit is exceeded or the balance is insufficient |
| Domain state failure | Aggregate or domain object: its current lifecycle state forbids the behavior | Reject shipping an already shipped order, deleting a running environment, or retrying a non-failed task |
| Invalid application input | Application use case: a command or query argument is invalid | Reject a use-case date range or option combination after transport parsing |
| Required-data absence | Application use case: required data is absent | Fail when the order that the use case must load does not exist |
| Application conflict | Application workflow: current application state, optimistic concurrency, or idempotency conflicts with the request | Reject a stale version or reused idempotency key with different input |
| Technical external-access failure | Application-owned outbound contract: a technical access or availability failure prevents use of a database, HTTP, cache, broker, file, or SDK capability | Translate a database outage or remote-client access failure while preserving its cause |

Transport parsing and bean validation belong to the primary adapter. Use the selected release's invalid-input outcome for application-owned command or query arguments, not as a replacement for adapter-local request decoding and validation.

## Boundary Rules

- Every project exception in domain or application code must extend `DomainException` or `ApplicationException`, or be replaced by the applicable jFoundry type.
- That rule covers named business and use-case failures. Do not replace a programmer or configuration precondition, such as a null or blank argument, with the invalid-input application exception. Leave that defect unexpected. Resolve the selected release's exception types and HTTP mapping from its documentation rather than from this skill.
- Do not encode a whole workflow's failures in one generic context exception such as `OrderFlowException`; split outcomes by domain rule, state, invalid argument, absence, conflict, or external access.
- Keep stable retryability in the contract that interprets it, such as a task-handler result or remote-outcome result. Do not make a generic exception the durable retry protocol when the selected framework or application port can express the decision.
- Represent expected remote outcomes in outbound results when possible. Reserve `ExternalAccessException` for technical access or availability failures.
- Convert the exception inventory into an architecture test. At minimum, project exceptions must extend `DomainException` or `ApplicationException`, and project `@RestControllerAdvice` / `@ControllerAdvice` declarations must be absent or explicitly allowed for a documented legacy protocol compatibility boundary.


- Domain code must not depend on application exceptions or HTTP concepts. Do not force a domain-owned port to depend on application exceptions. Prefer loading external data in the application service and passing the value into the domain model; when a domain-owned port is justified, express failures through domain-meaningful contract semantics.
- At an application-owned outbound contract boundary, an infrastructure implementation catches known client or driver exceptions, preserves the cause, and raises the selected release's technical-access outcome when the contract expects it. In Hexagonal Architecture this is normally an outbound contract and adapter boundary; Onion does not require those role names. Do not catch broad exceptions for this translation.
- When a shared SDK or client serves several applications, normalize protocol-level failures inside the SDK: a remote business-failure envelope becomes one typed SDK exception carrying the remote machine-readable code, business message, and error identifier. Adapters interpret that typed failure into their own outcome vocabulary; a raw remote code is not an application error code and must not by itself select retryability or the client-visible problem, because the same code can mean absence on one endpoint and rejection on another.
- The translated operator-visible message must state the remote business reason — the remote code and business message — beside the stable application code. A preserved cause and a server-side log are not a substitute for that fidelity when the failure lands in a task result, worker record, or admin surface. Bound the quoted remote text to its storage limit and keep secrets and stack traces out of it.
- Mark deterministic remote rejections — validation, state, and definition mismatches confirmed by the remote business code — as not retryable. Reserve retryable failures for technical access faults and remote codes documented as transient, and let the contract that retries make the final decision.
- Log the original cause at that same translation boundary when the translated failure will not reach the runtime HTTP exception handler. JFoundry's `ProblemDetailsExceptionHandler` logs `ExternalAccessException` only for HTTP requests. Task handlers, schedulers, polling, reconciliation, and other log-and-continue loops must not rely on it. Keep one ERROR log with the SDK/driver cause at the adapter or project translation function; do not log in domain code, exception constructors, or client-visible problem details. Stable business codes belong in workflow/API results; the raw stack belongs in server logs. Do not put secrets in either place.
- Use the selected release's documented persistence-failure translation boundary. Translate a duplicate key to the application-conflict outcome only when the adapter can identify the violated constraint as the intended business conflict. Do not treat every duplicate or integrity failure in a multi-table aggregate as “aggregate already exists.”
- Do not add runtime persistence-exception dependencies to application or domain code.
- Represent expected remote outcomes such as absence, business rejection, or conflict in the outbound contract result. The application interprets them as the selected release's absence, conflict, or domain outcome as appropriate; they are not automatically technical-access failures.
- Let expected domain and application exceptions pass through without indiscriminate wrapping.
- Apply passthrough only where the selected behavior is to translate or propagate a failure. A polling, reconciliation, or recovery loop whose selected semantics are log-and-continue must continue to the next item for both framework-classified failures and unrelated runtime failures; do not turn passthrough guidance into an unselected batch abort.
- Leave unexpected programming and configuration defects unexpected so runtime handling can produce a server error and diagnostic logging. Do not disguise them as business, invalid-input, or technical-access outcomes.
- When the selected runtime does not log an expected invalid-input failure, the client-visible detail is the only diagnostic. For a structured document or rule list, name the section, the rule identity when the item has one, and the field. Do not include the rejected value.
- Catch a JDK exception only at the call that throws it, and translate that known case into the located invalid-input detail. Do not catch `IllegalArgumentException` around an entire validation method and relabel every such exception as invalid input.
- Do not put credentials, tokens, connection strings, personal data, or other secrets in exception messages.

## Spring MVC Boundary

For Spring MVC HTTP APIs, resolve the selected release's supported web assembly and exception mapper from its runtime guide. HTTP status and response shape remain primary-adapter concerns; domain and application code should not select status codes. Prefer the runtime-provided `ProblemDetailsExceptionHandler`; add a `ProblemMapper` for stable application problem extensions before considering advice. Verify the release's mappings and client-visible detail policy before relying on them. When command idempotency is selected, rely on the selected release's built-in RFC 9457 `409` Problem Details mappings for `IdempotencyConflictException`, `IdempotencyInProgressException`, and `IdempotencyOutcomeUnknownException` (see `references/idempotency.md`) rather than re-mapping them in custom advice. Never include secrets or raw external-system details in client-visible messages.

The HTTP handler is not a general diagnostic bus. If an outbound translation is converted into a task result, port result, or swallowed by a recovery loop, log the cause at translation time even though the HTTP handler would have logged the same exception on a request thread.

## Testing

- Unit-test domain rules and lifecycle guards for the expected domain exception type.
- Test application services for invalid input, absence, conflict, and expected remote-outcome interpretation.
- Test that a known technical client or driver failure becomes the selected technical-access outcome with the identical cause.
- Test that a remote business-rejection code is interpreted per endpoint — the same raw code mapping to absence in one adapter and conflict in another — that the translated message quotes the remote reason, and that deterministic rejections are not retryable.
- Test that a translated technical failure which will not reach the HTTP exception handler still records the original cause at the translation boundary, for example through an ERROR log or an explicit diagnostic-logger contract.
- Test that expected domain/application exceptions pass through and unrelated programming defects remain unwrapped.
- Test that a structured invalid-input rejection names its section, rule identity, and field, and does not include the rejected value. Test that an unexpected failure inside validation is not rewritten into that rejection.
- Test polling, reconciliation, and recovery loops for their selected recovery semantics, including a framework-classified failure and an unrelated runtime failure.
- Convert the inventory to an architecture test that prevents a parallel business-exception hierarchy and unapproved advice.
- Test the selected runtime's documented HTTP mappings, verify raw external details are absent where the mapper promises that protection, and keep client-visible exception messages safe.
