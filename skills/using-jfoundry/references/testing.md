# Architecture And Integration Verification

Resolve the selected release's architecture-test artifact and rule entrypoints in the matching architecture documentation. Keep the selected annotations or rings in the analysis scope. Do not mix Hexagonal and Onion rules. Add optional CQRS or aggregate-repository rules only when the project uses those concepts; record temporary migration exceptions and remove them after cleanup.

Place the test in the module or test aggregate that can see the packages being analyzed. Verify the narrowest relevant scope first:

```bash
mvn -pl <module> -am test
```

Use `mvn test` for a single-module project or when the change crosses modules. Add focused runtime tests for selected persistence, transaction, broker, Outbox, Inbox, command idempotency (Mode A joint rollback, Mode B non-transactional remote execution and `OUTCOME_UNKNOWN` non-replay, and `409` Problem Details mappings), workflow/idempotency fail-fast startup config validation, startup framework schema verification (application migrations complete before framework checks, missing required tables fail startup before background workers start, and default verification needs no DDL privileges), or WebMVC behavior.

## Rule Coverage

Prove every architecture rule live, as the Architecture Guidance testing reference requires:

- For each role the project expresses with annotations, assert that the classes expected to carry it do. Count the application-core classes with the application role, the use-case interfaces with the primary-port role, and the adapter implementations with their adapter role. A count of zero means the role rules check nothing there.
- For each package-based rule, assert that its scope matches production classes, and re-prove the rules after a package rename.
- Count directly annotated port interfaces separately from models covered by package roles. Check that the outbound adapter can use its port's snapshot. A passing rule with no matching port interfaces gives no evidence about their shape.
- For a contract-owned vocabulary, reject a port returning a domain identifier even without a caller. For shared views, reject a field type owned by just one port direction. Exercise both failures with fixtures.
- For the inbound access policy, make the matched scope cover every primary adapter kind the project has, not only the technology-annotated ones, and keep a negative fixture for the policy.

## Architectural Unit Verification

For a project that declares in-process units:

- Assert that all intended unit declarations exist and cover the expected capability packages.
- Add a project allowlist rule for cross-unit targets: exposed application contracts and explicitly
  selected contract models. Prove that references to non-exposed internals fail.
- Verify that the selected calling path satisfies both role rules and unit boundary rules. Use the
  selected release's guide to choose the split recipe or a native collaboration policy; do not
  assume they have identical semantics.
- Keep the composition root and selected port API models excluded from the unit boundary check
  only, while they remain under role rules. If a native recipe removes them from additional
  checks, supply project rules preserving the intended role coverage. Prove that an excluded
  type's role violation and a remaining unit's boundary violation are still reported.
- When mutual calls are an accepted project decision, record the unit dependency edges and check
  cycles within each unit. Do not substitute a global package-cycle ban for that chosen policy,
  or disable the checks against additional unapproved edges.
- Verify stored-state ownership and semantic coupling separately; package-dependency tests do not
  establish either property.

Exact annotation and verification mechanics belong in the selected release's architecture-rule
guide, reached through `references/upstream-documentation.md`.

## Repository naming and aggregate adapter rules

When aggregate persistence is selected, record a project-local aggregate inventory first. Translate that inventory into narrow architecture rules for the project's chosen package layout:

- Interfaces called `*Repository` must represent aggregate lifecycle and command-side loading and, for jfoundry projects, be assignable to `AggregateRepository`.
- Non-aggregate application contracts for lookup, query, snapshot, event history, lease, or CAS responsibility must not use the Repository suffix.
- A MyBatis-Plus adapter for a single-root aggregate must use `MybatisPlusAggregateRepository` or the release-documented equivalent. A composite root-plus-dependents adapter must preserve complete synchronization and runtime weaving. A direct implementation must be an explicit recorded exception, not an untracked shortcut.
- Add a focused runtime test when adapter behavior depends on transaction boundaries, persistence observers, or domain-event context wiring.
- Application services that call `AggregateRepository.findById`, `findByIdForUpdate`, `add`, `modify`, or `remove` must own a transaction boundary: inject jFoundry `TransactionRunner` and call `run` / `call` inside the service method. A single versioned insert is included. Inline that boundary in the service that owns the workflow. A collaborator used only by that service does not take a second `TransactionRunner`. Do not create a `Transactional*` decorator for every use case. Do not invent a project-local transaction port. Record a red architecture test that rejects an aggregate load or write without that boundary.
- Do not wrap outbound HTTP, SDK, or broker calls in the same transaction that loaded the aggregate. This restates the Architecture Guidance transaction-boundary rule. Load a snapshot or lookup result, then call the external system outside the transaction.

## Outbound adapter and stored-state rules

These rules restate Architecture Guidance. They do not name business operations.

- Implementing a secondary port is not enough. Outbound adapters outside aggregate persistence translation must not depend on aggregate types or aggregate repositories, and must not invoke state-changing domain behavior. A persistence adapter may depend on the aggregate only to translate its state to stored state. Record a project-local architecture test for the dependency ban.
- When contexts share a database, compare each persistence mapping or statement with the stored-state ownership record from the Aggregate Persistence Preflight. Reject a mapping that names another context's stored state even when the Java type does not depend on that context. Check JPA `@Table`, MyBatis-Plus `@TableName`, or table identifiers in JDBC or XML statements. Do not treat a package-dependency test as this check.

## Domain type semantics and naming rules

Record a project-local semantic inventory before writing marker or naming rules. At minimum, guard the selected meaning of `Identifier`, `ValueObject`, `BaseAggregateRoot`, `BaseEntity`, `DomainEvent`, `Request`, `Response`, `Repository`, `Store`, `Lookup`, `QueryPort`, `Gateway`, `Port`, `Adapter`, and `Client` for the packages being changed.

Marker-based rules can pass vacuously when no type carries the marker. Add a marker coverage assertion for the semantics the project actually uses, and record narrowly scoped migration exceptions with reasons. For example, non-ID, non-event domain records should implement `ValueObject` unless the inventory explicitly classifies them otherwise; `Gateway` should be an application outbound contract, while `Adapter` and `Client` remain outer-adapter implementation names.

Architecture tests validate the project's selected meanings; they do not infer aggregate ownership from names alone. Read `references/upstream-documentation.md` for exact architecture-rule entrypoints and runtime test requirements.

## Exception and problem mapping rules

When failure behavior is selected, convert the Exception And Problem Contract Preflight into tests:

- domain and application exception types extend `DomainException` or `ApplicationException`;
- expected domain, application, and external-access failures map through the selected runtime, such as `ProblemDetailsExceptionHandler`;
- application `ProblemMapper` beans are tested for custom problem types and extensions;
- project `@RestControllerAdvice` / `@ControllerAdvice` declarations are forbidden unless a narrow legacy protocol compatibility exception is recorded;
- scheduler, job, and outbound-result retry classification is tested without turning a generic exception into the durable retry contract.
- polling, reconciliation, and recovery loops retain their selected log-and-continue semantics for both framework-classified failures and unrelated runtime failures.
