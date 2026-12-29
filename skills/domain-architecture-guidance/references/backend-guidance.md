# Backend Guidance

## Scope

This reference covers backend responsibilities. For presentation decisions in any client or server-rendered view, use [Presentation architecture](presentation-architecture.md).

Primary backend targets:

- Java/Kotlin: Spring, Spring Boot, Spring Modulith, Jakarta EE, Quarkus, Micronaut, plain Java.
- C#/.NET: ASP.NET Core, Minimal APIs, controllers, application services, EF Core, MediatR-style command/query handlers, class library boundaries.
- Go: HTTP/RPC services, package boundaries, interfaces at consumer side, persistence adapters, event/message integrations.
- Python: FastAPI, Django, Flask, Celery, SQLAlchemy, Django ORM, service/application layers, domain modules.

Prefer existing codebase conventions over textbook layouts.

Use `architecture-constraints.md` for architecture-style dependency and call-path rules. Use
`hexagonal-architecture.md` for Hexagonal roles, port ownership, and adapter direction. This file
translates confirmed decisions into ecosystem idioms; it does not define those rules.

## Application decisions

Trace each shared rule through the relevant previews, commands, transition guards, scheduled
actions and batch queries. Compare outcomes for the same facts. Keep additional restrictions,
such as a scheduler's due time, specific to their use. A shared rule needs no separate module.

Derive the expected outcome from the business rule before looking at the implementation.
Exercise real entry points with equivalent facts, substituting external dependencies where
needed. Test the intentional differences as well. Two callers can agree on the same mistake.
Use automated checks for dependency boundaries and observable behavior. Reserve semantic review
for ownership, redundant decisions and whether an abstraction serves an actual use.

1. The domain owns state changes and invariant checks. A pure specification evaluates supplied
   facts, including the decision time when relevant. Give each use its rejection meaning and
   define evaluation order when more than one rule can fail. A read-only action may need no
   state transition.
2. The application assembles authorized facts, checks ownership and distinguishes missing evidence
   from a negative answer. Batch related reads for collections. A decision may identify an action,
   whether it is enabled, a safe reason and a target identity. Omit actions that would disclose
   an inaccessible resource.
3. A preview or a scheduled job's candidate list can become stale. On command execution,
   refresh facts and verify authority and target even for automated work. Protect the check
   and write with the chosen concurrency mechanism. For high-contention shared counters,
   quotas, capacity slots, or sequence generators, prefer lock-free atomic conditional updates
   (such as guarded counter increments) over holding a pessimistic `FOR UPDATE` row lock across
   a wide command transaction; when a pessimistic lock on a shared quota or sequence row is
   unavoidable, run unlocked fast-fail prechecks first and acquire that hot-row lock as late as
   possible right before commit so unrelated inserts or catalog queries never serialize behind
   it. Check operation identity before side effects, reject obsolete callbacks and distinguish
   a cancellation request from a terminal result.
4. Adapters translate the contract. A client may localize a reason and refresh a snapshot.
   It cannot authorize a command or infer permission from a status label. Treat an unknown
   contract version conservatively.

**Sketch.** For a packed shipment, a hold takes priority over missing payment evidence or
nonpayment. An authorized user may dispatch before the scheduled time. For shipments already
due, the job's eligibility filter should match the same dispatch decision.

| Payment | Hold | Preview | Submit | Due batch |
| --- | --- | --- | --- | --- |
| paid | no | allow | allow | include |
| unpaid | no | unpaid | unpaid | exclude |
| unknown | no | missing | missing | exclude |
| paid | yes | held | held | exclude |
| unpaid | yes | held | held | exclude |
| unknown | yes | held | held | exclude |

Keep indexed filtering where useful. Test an exact filter against the shared decision, including
missing values. For a broader candidate query, verify that it includes every eligible item in
scope. In both cases the job must recheck eligibility and due time before dispatch. Test that a
new hold, a revoked permission, a changed target or a competing dispatch after selection prevents
the original action. Verify separately that an authorized user can still release the hold.

### Command Intent And Idempotent Replay

When a state-changing command can be retried after a lost response, network failure, or
stateful-view failover, protect it with an explicit intent (idempotency) key across the
interaction and application boundaries:

- **Fix the intent key before confirmation and pass it unchanged**: The interaction boundary
  (or upstream caller) fixes the intent/idempotency key before user confirmation and forwards
  the exact same key on retry or fault replay. Never generate a fresh UUID inside a submit
  callback, controller, or retry wrapper; generating a key during submission turns a replay
  into a duplicate command.
- **Verify scope, semantic fingerprint, and authorization on replay**: Scope each idempotency
  record by logical operation and intent key. Reject key reuse with mismatched command
  parameters as a conflict rather than silently returning an unrelated receipt, and re-verify
  caller authorization whenever returning a recorded outcome.
- **Local-transaction commands (idempotent replay allowed)**: When a command's entire effect
  lives in one local database transaction (including local aggregate writes, workflow start,
  or outbox insertion), record the idempotency entry in the same local transaction as the
  business write. Prefer an insert-first path backed by a unique database constraint: include
  already-known correlation or workflow identifiers in the initial insert instead of following
  with a separate reload-and-update, and avoid redundant pre-insert lookups inside the
  transaction (when supporting legacy command-type aliases, combine them into one indexed
  lookup rather than sequential queries). A failure before commit rolls back both together; a
  failure after commit allows a replay with the same intent key to return the stored
  lightweight result summary without repeating the write.
- **External remote side effects (`OUTCOME_UNKNOWN` forbids automatic replay)**: Never hold
  a local database transaction open across an outbound HTTP, RPC, or broker call (see
  Transaction Boundaries in `architecture-constraints.md`). Persist an in-progress intent
  record before the remote call and settle it afterward. If the remote call times out, fails
  ambiguously, or crashes mid-flight, record `OUTCOME_UNKNOWN` and forbid automatic replay;
  require explicit remote reconciliation or manual verification before allowing a new intent.

## Runtime Integration Boundary

When a selected runtime introduces manual assembly or global cross-cutting behavior, record an
**application runtime integration policy** before choosing packages. Decide whether a distinct
composition-root package is useful, what it owns, and which outer packages it may depend on. Use
names such as `boot`, `bootstrap`, or `runtime` only as project conventions; do not prescribe one
name or create a cross-framework abstraction.

Classify by scope and reason to change, not merely by framework annotations or HTTP imports:

- Keep protocol-local entry mapping in the matching primary adapter: controllers, transport DTOs,
  tool methods, message listeners, and their protocol-specific result mapping.
- Put framework assembly and application-global cross-cutting behavior in the selected composition
  root when that improves ownership: manual bean/service registration, global exception policy,
  filters/interceptors, security chains, and global serialization configuration.
- A global exception component may remain in a protocol adapter when it is deliberately owned and
  versioned as that protocol's local contract. Record that exception rather than treating either
  placement as universal.
- Keep business code independent of the composition root, including the adapters of a business
  unit. The composition root may depend outward on adapters and application services; no business
  unit may depend on it, directly or through a static helper defined there. A helper that an
  adapter needs belongs to that adapter or to the adapter's own technology package.

Do not introduce a distinct composition-root package for one trivial configuration class unless
the project already has that convention or the separation makes a real dependency boundary clearer.
For a different runtime, replace only the outer assembly according to that runtime's conventions.

## Java and jMolecules

Use jMolecules when the project wants architecture concepts to be explicit in Java/Kotlin code and validated by tools.

Appropriate uses:

- Annotate domain building blocks: aggregate root, entity, value object, repository, domain event.
- Mark package or type roles for Layered, Onion, or Hexagonal Architecture.
- Mark CQRS concepts such as command, command handler, query model, or dispatcher.
- Add ArchUnit, https://www.archunit.org/ and https://github.com/TNG/ArchUnit, or jQAssistant checks around declared concepts.
- Generate or improve documentation from code-level architecture metadata.

Do not add jMolecules annotations mechanically. Use them when they improve readability, validation, documentation, or integration.

Prefer package-level annotations where the whole package has a stable architectural role. Prefer class-level annotations when packages are mixed or migration is incremental.

A package-level annotation applies only to the types declared in that package; it does not extend to sub-packages. In a capability-first layout, declare the role on each package that holds role types, or on the types themselves: an annotation on a root package that contains only its package declaration marks no business type. Check the selected jMolecules integration version for a parent-package lookup option rather than assuming one applies.

Use ArchUnit, https://www.archunit.org/ and https://github.com/TNG/ArchUnit, for architecture unit tests when Java/Kotlin boundaries should be enforced continuously. Good targets include dependency direction, forbidden framework dependencies in the domain, package access rules, adapter isolation, and consistency between jMolecules annotations and package structure.

## C# and .NET

jMolecules is not the implementation model for C#. Translate concepts into idiomatic .NET structures:

- Use projects or namespaces to express dependency boundaries, for example `Domain`, `Application`, `Infrastructure`, and `Api` when the codebase already follows that shape.
- Keep domain objects free from ASP.NET Core, EF Core, messaging, serialization, and dependency injection dependencies when the domain is behavior-rich.
- Use EF Core mappings, configuration classes, or persistence models outside the domain when persistence concerns would pollute the model.
- Use application services or command/query handlers to orchestrate use cases, transactions, authorization checks, and calls to ports.
- Use architecture tests when available, especially ArchUnitNET, https://github.com/TNG/ArchUnitNET, or NetArchTest/custom assertions when that better fits the project.

Do not force MediatR, repository abstractions, or CQRS into simple CRUD applications. Use them when they clarify use cases, reduce coupling, or support different read/write models.

Use ArchUnitNET for architecture unit tests when C#/.NET boundaries should be enforced continuously. Good targets include assembly and namespace dependencies, forbidden ASP.NET Core or EF Core dependencies in the domain, layer access rules, adapter isolation, and consistency between project references and the chosen architecture.

## Go

Translate architecture concepts into package boundaries and dependency direction. Do not copy Java-style class hierarchies.

- Keep domain packages small and behavior-oriented when the domain is rich.
- Put interfaces near the consumer when practical, especially for outbound ports used by application or domain services.
- Use application/usecase packages for orchestration, transaction boundaries, and coordination with adapters.
- Keep database, HTTP, queue, and framework code in adapters or infrastructure packages.
- Avoid a repository interface for every table. Add interfaces where they protect domain/application code from volatile infrastructure or improve testing of business logic.
- Prefer explicit functions and structs over abstract factories or inheritance-style patterns.

## Python

Use DDD and ports/adapters selectively because Python frameworks often encourage pragmatic vertical slices.

- For Django, avoid fighting the framework when the app is CRUD-heavy. Extract domain services or pure domain modules only where rules become complex.
- For FastAPI/Flask, use routers/controllers as delivery adapters, application services for use cases, and infrastructure modules for persistence and external systems.
- Keep pure domain logic independent from ORM models when persistence concerns would obscure invariants.
- Use protocols, abstract base classes, or duck typing only when they clarify a boundary.
- Avoid deep package trees for small services.

## Client Applications

Apply backend guidance and the same domain-modeling and architecture decision discipline only when the client owns
meaningful local business behavior. Keep UI state management, rendering, transport integration, and
platform framework concerns outside the domain model. Prefer the host platform's conventions and
retrieve current platform documentation when an implementation decision depends on a framework API.

## Replaceable workflow execution

For a business application using a workflow engine, keep eligibility, remote evidence, recovery
decisions and user-facing progress with the business owner. Use the selected architecture's
dependency direction. In a ports and adapters design, express the required business operations
in application-owned ports. Translate execution plans and results in secondary adapters. Enter
business handlers and callbacks through inbound application contracts. Keep vendor task types,
lease owners and table layouts outside the business core.

Use a replacement test. Substitute the execution port, exercise a business decision and prove the
same externally visible result. Show that an engine dependency in the business core would fail
the selected boundary check. Avoid creating a second general-purpose engine API or implementing
a second runtime solely to demonstrate replaceability.
