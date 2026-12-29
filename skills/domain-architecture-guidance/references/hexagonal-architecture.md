# Hexagonal Architecture / Ports And Adapters

Use this when the selected architecture is Hexagonal / Ports and Adapters, or when reviewing whether ports, adapters, application services, and dependency direction are modeled correctly.

## Core Flow

```text
Primary Adapter -> Primary Port / Application Service -> Domain
Application or Domain Core -> Secondary Port -> Secondary Adapter
```

Inside/core code should not depend on adapter implementations. Adapters depend on the application core, never the other way around. How a primary adapter may enter the application core is a project decision; see Inbound Access Policy.

Hexagonal Architecture defines port direction and inside/outside boundaries; it does not prescribe
one package tree. For non-trivial business applications, prefer business capability as the first
organization axis and place inbound/outbound role packages inside that capability. A small project
may keep global `application.port.in` and `application.port.out` packages when they remain easy to
navigate.

Example capability-oriented shape:

```text
application.claim.command.port.in
application.claim.query.port.in
application.claim.query.port.out
application.claim.query.view
```

The `port.in` / `port.out` package names are a project or framework convention for making direction
locatable, not a structure mandated by Cockburn.

## Roles

- Primary Adapter: inbound driver such as REST controller, RPC endpoint, CLI command, scheduler, or message listener.
- Primary Port: inbound contract exposed by the application core to primary adapters.
- Application Service: use-case implementation and orchestration boundary; loads aggregates, invokes domain behavior, coordinates transactions, and calls secondary ports.
- Secondary Port: outbound need expressed by application or domain core.
- Secondary Adapter: implementation of a secondary port, such as persistence, external API client, broker sender, cache, file storage, or SDK adapter. It translates that contract. Implementing the port does not let it load aggregates and invoke state-changing domain behavior.

## Inbound Access Policy

Decide once how a primary adapter may enter the application core, and record the choice with the other Hexagonal decisions:

- **Port-only**: every primary adapter depends on primary-port contracts and on the models those contracts expose. It does not depend on application services, their implementation classes, or application internals.
- **Direct application**: a primary adapter may also call application services directly.

Port-only is usual when the project uses business-named `*UseCase` contracts, because the port is then the only inbound contract a primary adapter compiles against. Direct application access is a valid project choice; do not present it as a Hexagonal violation. Native jMolecules Hexagonal rules accept both, so a port-only policy needs a project rule. Check the selected release's rule guide before assuming a rule covers it.

Record model ownership separately from the access policy. Decide what a contract may reference
and what a driver may reference directly. With port-only access, an application command or result
may reuse explicitly selected stable identifiers, value objects or enums within its own unit when
meaning and evolution coincide. This does not grant the driver direct access to those values.
Keep entities, aggregate roots, repositories, domain services and specifications internal under
this policy. A value containing an entity or a service reference needs the same scrutiny.

Compare the cost of converting a value with the cost of coupling independently evolving models.
For cross-unit contracts, external APIs and persisted messages, check compatibility and ownership
before sharing. With independent vocabulary, translate behind the port. Check the port and its
models even before a caller exists. Verify that a permitted contract passes, direct driver access
still fails and outbound models cannot enter the inbound contract.

Sketch: a local command factory accepts an order number and constructs the approved identifier.
A controller supplies the number. A queued job keeps its own payload so a provider SDK upgrade
cannot silently change the data needed for replay.

Whichever policy is chosen applies to every kind of primary adapter the project has, not only to HTTP controllers. Enumerate them before writing the rule: REST or RPC controllers, UI or administration views, message listeners, schedulers, polling workers, and CLI commands. An adapter kind left outside the rule is a second, undocumented policy.

Under port-only, the failure types that a contract names as expected outcomes belong to that contract and may cross the boundary with it. Helpers that only build, classify, or render failures stay behind the contract.

## Adapter Package Direction

Adapter direction should be locatable in a Hexagonal project. Two equivalent project conventions are valid: `adapter.in` / `adapter.out`, or `adapter.primary` / `adapter.secondary`. The first names direction from the application's perspective; the second uses Cockburn's role terms. They carry the same Primary/Secondary Adapter semantics and must not be mixed within one project, except during an explicitly bounded migration.

Select the convention in the architecture decision and make the architecture test enforce it. This is a project or framework convention, not a package tree required by Hexagonal Architecture. Onion projects use ring terminology instead and do not adopt either direction pair.

## Adapter Internal Organization

Hexagonal Architecture defines adapter direction and dependency rules, not a single package taxonomy inside the adapter area. Organize adapter internals by the dominant technical reason to change:

- Primary adapters may group HTTP/API transport DTOs separately from controllers, for example `adapter.in.web.order.request` and `adapter.in.web.order.response`.
- Primary adapter request/response DTOs should stay adapter-local. They model transport shape, validation annotations, serialization names, and API compatibility.
- Primary ports should expose use-case contracts with application-owned input/output models, often named `*Command` / `*Result` or equivalent project terms.
- Secondary adapters may group by technical shape first, then business feature or external system: `persistence.<aggregate-or-feature>`, `lookup.<feature>`, `query.<feature>`, `projection.<feature>` when applicable, `client.<external-system>`, `messaging.<topic-or-system>`, `file.<feature>`, `cache.<feature>`.
- `lookup.<feature>` contains read-only facts needed by a command workflow or domain decision. It is not a page, report, or query-use-case adapter merely because it executes a database read.
- `query.<feature>` contains read-only query adapters. When an adapter consumes an event or state change to materialize or refresh a query-optimized read model, use an optional `projection.<feature>` category instead. A projection writer may update a read model, but it is not a query adapter or a business-command handler.
- `projection` is conditional CQRS vocabulary, not a universal package or suffix. It does not require Event Sourcing; a normal state-change notification can drive the update.
- Remote SDK/HTTP integrations should usually sit under a technical category such as `client.<external-system>` when several external systems share the same adapter style.

Example:

```text
adapter.in
  web
    order
      OrderController
      request
      response
application
  port.in
    SubmitOrderUseCase
    SubmitOrderCommand
    SubmitOrderResult
adapter.out
  persistence
    order
  lookup
    credit
  query
    order
  projection          # only for event/state-change-driven read-model updates
    payment
  client
    payment
    shipping
```

Avoid treating HTTP `Request`/`Response` classes as domain entities or as primary-port models. Avoid flattening every external system directly under `adapter.out` when a `client.<system>` grouping would make the adapter type clearer.

## Command Use Cases And Dispatchers

When CQRS commands are exposed through a Hexagonal primary boundary, use a business-named
`*UseCase` primary port for each application operation and let its command handler implement that
port. The command is the input model; the use case is the inbound contract; the handler is the
application implementation. A controller, message listener, CLI, or scheduler calls the relevant
use case directly.

```java
@PrimaryPort
public interface SubmitOrderUseCase {
    void submit(SubmitOrderCommand command);
}

@Application
@CommandHandler
final class SubmitOrderCommandHandler implements SubmitOrderUseCase {
    @Override
    public void submit(SubmitOrderCommand command) {
        // Orchestrate the command and invoke domain behavior.
    }
}
```

Do not add a fixed `OrderCommandDispatcher` whose overloaded `dispatch(...)` methods only delegate
to statically known handlers. That layer has neither generic routing nor business orchestration. A
real `CommandDispatcher` or command bus is appropriate only when commands must be routed at runtime
through a shared pipeline, for example from multiple generic message transports, through pluggable
handler registration, or through a common dispatch concern.

## Primary Port And Application Service Naming

Primary ports are contracts. Application services usually implement those contracts and contain the use-case orchestration.

Java/Kotlin examples may use `*UseCase` for the primary-port contract and `*Service` for the application-service implementation:

```java
@PrimaryPort
public interface SubmitOrderUseCase {
    void submit(SubmitOrder command);
}

@Application
final class SubmitOrderService implements SubmitOrderUseCase {
    // Load aggregates, invoke domain behavior, call secondary ports, save results.
}
```

Under the port-only policy, the primary adapter depends on the primary port, not on the concrete service:

```text
OrderController -> SubmitOrderUseCase -> SubmitOrderService
```

This differs from secondary ports:

```text
SubmitOrderService -> PaymentGateway -> PaymentGatewayAdapter
```

Do not treat every type named `UseCase` as the implementation. In this command-oriented convention,
`*UseCase` is the inbound contract and the `*CommandHandler` is its implementation. Other projects
may use `*Service` implementations, but must document the meaning consistently.

## Use-Case Cohesion

One business command keeps one primary port and one application entry type. That entry sequences the use case. It does not accumulate every step as its own dependency.

Split a step into a named collaborator in the same application capability when its recovery differs: it commits separately, retries independently, or compensates without rolling back the other steps. Different error codes inside one atomic transaction are not a separate step. Consecutive changes that share that transaction stay in one collaborator. Typical splits are claim versus execution versus settlement, idempotency reservation versus the business change, and loading a command versus recording its outcome. Each collaborator owns the ports it needs. The entry depends on those collaborators, not on the ports behind them, and the composition root wires the ports. The entry calls the collaborators in order and keeps the use-case contract.

Do not create a primary or secondary port for each step. A collaborator is an application implementation detail, not a new inbound or outbound boundary. Do not move the sequence, transaction demarcation, or technical workflow into an aggregate, a domain service, or a secondary adapter. Domain types keep the decisions and state transitions; application collaborators coordinate them.

Keep transaction boundaries aligned with real recovery boundaries rather than splitting consecutive local writes or pure read checks into extra commits. While outbound HTTP, RPC, or broker calls must stay outside local database transactions, unnecessary transaction fragmentation multiplies durable log syncs under strict persistence durability. Likewise, when a multi-step flow repeatedly needs immutable identity fields or rarely changing read-only catalog configuration, pass stable immutable context through the step input or add a short-TTL read cache inside the secondary lookup adapter instead of reloading the same static rows from the database in every step.

Dependency direction and architecture tests do not prove this cohesion. A service can depend only inward and still be a procedural script. Review the entry type when its constructor lists collaborators that belong to different steps.

Two signals usually show that an entry has become a container for steps:

- its constructor lists more than about seven dependencies, or dependencies that belong to different steps;
- its public methods fall into groups that use disjoint sets of those dependencies, for example one short method per workflow task that each needs one or two ports.

Group the methods by the dependencies they use. Each group is one step: give it a named collaborator that owns those ports, so that a constructor states what its class needs instead of the union of a whole flow. When a workflow schedules each step as its own retryable task, each step is usually its own inbound use case with its own primary port and implementation. Do not implement the steps as methods of one application service that task handlers call directly; that service needs every port of every step, and the step list then lives in the workflow definition, the handler registration, and the service. The number is a review trigger, not a limit.

## Secondary Port Ownership

Place a secondary port by consumer ownership:

- If an application service needs workflow context, command enrichment, a read model, or a query shape, put the port near the application service.
- If a domain service or policy needs an external fact to make a domain decision, put a narrow domain-facing port near that domain service or policy.
- Keep domain-facing ports small and named by domain meaning, such as `CreditLimitPolicy`, `CustomerCreditLimit`, or `EnvironmentAvailability`.
- Do not move broad page, reporting, or integration ports into the domain just because one domain service needs one method. Split a narrow domain-facing port instead.

Aggregate repositories are DDD repository contracts for aggregate lifecycle and command-side loading. In Hexagonal implementations they are outbound contracts implemented by infrastructure, but do not duplicate them as generic application `port.out` interfaces.

Count the application capabilities that use a secondary port. A port with one consumer stays in that capability. When a second capability needs the same contract, move the port to the capability that owns the relationship with the target system or stored state, or to a narrowly named integration capability when no business capability owns it. Leaving it under the first consumer makes every other capability depend on that consumer's package. Do not collect such ports in a broad `shared` or `common` package.

## Port Granularity

Open a secondary port for a target system or a stored state, and give it the operations the application needs from that target. Split it only when a part must be replaced, faked, retried, or owned separately, or when it protects a model. One port per operation adds no boundary: a caller then needs several ports for one piece of work, and a use case that touches many targets ends up with a constructor listing all of them. Do not merge unrelated targets into one wide port to avoid that; group by target.

Keep a port census when reviewing. A port with no implementer or no consumer is dead code. A port with several implementers should be a recorded decision.

## Capability Collaboration

Organizing the application layer by capability helps only while capabilities can be read and changed separately.

- A capability uses a business operation of another capability through that capability's primary port, not through its service class or step collaborators.
- A capability uses another capability's secondary port only when that capability owns the relationship with the target (see Secondary Port Ownership). Otherwise ask the owning capability through its primary port.
- Check dependencies between application capabilities for cycles at capability granularity, not only between `domain`, `application`, and `adapter`. A cycle between two capabilities usually means a responsibility sits in the wrong one or that a third capability is missing.

## Port Model Ownership

A Primary Port should not import models owned by a Secondary Port package, and a Secondary Port
should not import models owned by a Primary Port package. That creates a hidden dependency between
two independently directed boundaries and makes whichever port owns the model accidentally more
fundamental than the other.

Keep a model used by just one direction with its owning port. For example, a snapshot returned
only by a secondary port belongs with that port. Its adapter translates the stored representation
into the snapshot. Keep the snapshot separate from application services and persistence entities.

If both contracts share a query or view model, place it in a neutral application capability package,
such as `application.claim.query.view`. Keep transport request/response DTOs in the primary adapter,
and keep persistence/remote-system data models in the secondary adapter. Do not move application
views into the domain merely to make them reusable.

Follow the field types as well. A shared view containing a primary-port identifier still makes
the secondary adapter depend on the primary contract. Move a genuinely shared identifier to the
owning capability's neutral vocabulary, or map a secondary result to the primary result in the
application core when the two have different meanings.

## Boundary Checks

- Primary adapters should not call secondary adapters or repositories directly.
- Application services should not depend on concrete persistence, HTTP, broker, cache, SDK, or framework adapter types.
- Secondary adapters should translate external DTOs, status codes, and persistence models before returning to core code.
- Implementing a secondary port is not use-case orchestration. The adapter translates the outbound contract into technology, or into another context's application contract. Loading an aggregate and invoking state-changing domain behavior stays in an application service of the owning context.
- A persistence adapter may depend on an aggregate only to translate between its state and stored state. Other secondary adapters must not depend on aggregate types or aggregate repositories. Do not encode business operation names in this rule.
- Ports should represent meaningful variability, external dependency, test boundary, or model protection. Avoid one-interface-per-class abstractions and one-interface-per-operation ports; see Port Granularity.
- Primary and Secondary Ports should depend on application- or domain-owned models, not on models owned by the opposite port direction.
