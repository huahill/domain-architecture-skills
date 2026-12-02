# Spring Runtime Assembly

Use this reference only when a project explicitly selects Spring Framework, Spring Boot, or a Spring-specific jfoundry starter. Otherwise keep framework-neutral dependencies and assembly.

## Assembly Rules

- Put Spring Boot starters, the main class, global configuration, component scanning, and runtime wiring in the runtime assembly module/package, commonly `boot`.
- Keep domain code free of Spring. Keep application code free of HTTP, JPA, mapper, broker-record, and client-SDK types.
- Resolve the selected release's Spring dependency-management entry and runtime artifacts from its documentation or BOM. Do not copy coordinates from this skill.
- The business JPA or MyBatis-Plus persistence starter does not imply Outbox, Inbox, a broker, or a distributed lock. Add those only when the use case selects them.
- When JPA entities sit outside the package of the Spring Boot application class, register their package with `@EntityScan`. Entity registration is separate from schema management: keep Flyway or Liquibase as the application-owned schema authority and do not use Hibernate DDL creation for jfoundry tables.
- Treat Spring Boot AOT + GraalVM Native Image support as capability-specific. A successful base consumer does not certify a selected persistence store, broker, distributed lock, or dispatch combination; verify the selected release's matching Native integration evidence before making that project claim.
- When an application serializes its own event payload types in a Spring Boot AOT + GraalVM Native Image, register the application-owned types for AOT binding as required by the selected Spring Boot version. Framework hints cannot infer arbitrary business payload types.

## Application Boundaries

Inject jFoundry `TransactionRunner` from `jfoundry-transaction-core` (Spring Boot auto-configures `SpringTransactionRunner`) and call `run` / `call` inside the service that owns the workflow. A versioned aggregate `add`, `modify`, or `remove` requires that active transaction even when it is the only write; a single insert is not exempt. `findById` and `findByIdForUpdate` require the same boundary. Keep a load and its later modification in one transaction, and keep outbound HTTP outside it. Do not create a project-local `UnitOfWork` port or a `Transactions` helper. Java/Spring code talks about transactions, not Unit of Work. Do not create a separate `Transactional*UseCase` decorator for every use case. Workers must call `TransactionRunner` for the short database section and keep outbound HTTP outside it, applying the Architecture Guidance transaction-boundary rule rather than a Spring-only exception. `run` / `call` do not declare checked exceptions; translate adapter-level checked failures before they enter the callback.

For Spring MVC, HTTP response mapping remains a primary-adapter concern. Domain and application code select domain/application outcomes, not HTTP status codes. Use the selected release's web integration only when the project chooses its problem-response mapping.

Outbox, Inbox, broker, lock, and dispatch decisions remain optional capabilities. Read their specialized references before selecting a starter. For non-Spring runtimes, do not reuse Spring Boot starters.

Read `references/upstream-documentation.md` for exact auto-configuration conditions, transaction annotations, properties, proxy constraints, and exception mappings.
