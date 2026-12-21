# JFoundry Architecture Landing

Use this reference only after the project has selected an architecture style through existing evidence, an explicit decision, or `domain-architecture-guidance`. Native jMolecules architecture annotations and the selected jfoundry release's rules express that decision; they do not make it.

## Choose The Matching Shape

| Selected style | Template and project rule |
|---|---|
| Hexagonal | Copy `assets/templates/structure/hexagonal-package-structure.txt`. Use one selected adapter vocabulary: `adapter.in/out` or `adapter.primary/secondary`. |
| Onion | Copy `assets/templates/structure/onion-simple-package-structure.txt`. Use inward rings and `infrastructure`; do not introduce Hexagonal direction packages. |
| Existing or simple CRUD | Preserve established boundaries. Do not add Hexagonal or Onion packages only to use architecture annotations. |

Package roles are not Maven-module requirements. A balanced project may use `domain`, `application`, one outer `adapter` or `infrastructure` module, and a runtime assembly module. Split an adapter module only for a real build, ownership, deployment, or dependency-isolation boundary.

## Lifecycle Transitions

Start with the confirmed legal transitions and rejection rules. Keep simple checks local.
When multiple behaviors need a transition table, check whether the selected release provides
`StateMachine` and `Specification`. Prefer the supported domain primitives over a parallel
engine or predicate hierarchy. Keep the current state and its mutation in the aggregate.
Evaluate guards against in-memory facts. The application coordinates loading, concurrency
checks and persistence. Recheck a preview when executing a command.

Test invalid transitions, competing commands and repeated or stale callbacks. Separate an
event that requests a transition from a business fact the aggregate chooses to publish.
Consult the selected release through `references/upstream-documentation.md` for supported
features and failure semantics. Do not assume a capability exists in an older project.

### Application decisions and reusable rules

For each shared rule, check the selected release documentation for the capabilities below.
Keep a simple one-off check local. Avoid a class per condition or a second evaluation engine.

- Use a `Specification` for a reusable yes-or-no question over supplied facts. A method reference
  or lambda can suffice. Combine conditions when they share one rejection meaning.
- Use a `Requirement` to pair a condition with a rejection code for a particular operation.
  When reasons differ, keep separate ordered specifications so the first failure determines
  the reason. Share the order across preview and execution of that operation.
- Use a `StateMachine` for legal transitions when a table is justified. Reuse a specification
  as a guard where the same condition applies. A read-only decision needs no synthetic transition.

Keep the choice of facts, authorization scope, target identity and operation vocabulary in
the business project. Use its chosen transaction and concurrency mechanisms to recheck the
decision before mutation, including scheduled execution. Test simultaneous failures, unavailable
evidence and stale previews. Compare final batch eligibility with the same decision on identical
facts. In a shared-rule test, call each use case and assert an independently specified result.
Computing the assertion with the production predicate would hide a defect common to both paths.
For a rejected command, check the reason and a prevented side effect such as an outbound send.
A passing specification unit test alone leaves the caller wiring unverified.

When upgrading a snapshot, verify the actual resolved artifact before relying on a newly
documented capability.

## Hexagonal Landing

In a selected Hexagonal analysis scope, express the application core, inbound contract and driver, and outbound contract and implementation using native jMolecules architecture annotations and the selected jfoundry release's architecture rules. Use package annotations only for homogeneous role packages; otherwise annotate the relevant type. A package annotation reaches only the types declared in that package, not its sub-packages. In the capability-first layout an annotation on the `application` root package marks no business type, so declare the application role on each capability package that holds application code. Resolve the exact annotation and lookup semantics through `references/upstream-documentation.md`, and add the role coverage assertions from `references/testing.md`. Aggregate repositories remain domain contracts and may also be outbound contracts. Do not duplicate an aggregate repository merely to create an application interface.

Keep port roles on the interfaces so that checks for directly annotated ports still see them.
Where the selected release supports package roles, also annotate a homogeneous port package to
cover its dedicated models. Check the release's interface requirements before applying a port
annotation directly to a record. Check nested model types for opposite-direction dependencies
before assigning the whole package a role.

Match the recorded inbound policy and vocabulary ownership to the selected release's rule guide.
When a rule set requires an independent contract vocabulary, translate domain identifiers and
enums behind the port. For selected local domain values, use the release's supported
options or independent rules. Verify the exact allowed types and prove that a driver still
cannot name them directly. Check cross-unit public models separately. Keep an executable
counterexample for an outbound port model used in an inbound signature.

## In-Process Architectural Units

Use this landing only when the project has explicitly selected several capabilities as units in
one process. Consume the unit roots, responsibilities, collaboration edges, and ownership from
Architecture Guidance. In the selected capability-first layout, declare one native jMolecules
unit at each chosen capability package; do not infer bounded contexts or deployment boundaries
from that layout.

Select a calling-side path that satisfies both role rules and unit boundary rules. For the split
verification recipe, cross-unit calls enter exposed primary ports from the calling unit's
application code, and the calling unit explicitly permits its application role to refer to other
units. Adapter-mediated collaboration is a different policy; consult the selected release's
architecture-rule guide before choosing it rather than assuming the split recipe supports it.
Onion projects use their selected application-ring boundaries without adopting Hexagonal port
vocabulary. These are landing decisions, not universal DDD rules.

Keep the composition root outside every business unit. Each unit owns the contract models it
exposes; decide which parameter and result models callers may reference and where model
translation belongs. Do not broaden exposure or invent shared models merely to make tests pass.
Resolve the exact declarations, rule composition, exclusions, and supported calling paths through
`references/upstream-documentation.md` for the selected release. Apply the project obligations in
`references/testing.md`.

## Project Constraints

- Primary adapters enter the application through the project's recorded inbound access policy and never call a repository, mapper, or secondary adapter directly. A port-only policy is a project decision: do not assume a native rule enforces it, and add a project rule that covers every adapter kind.
- Keep HTTP request/response DTOs in primary adapters and application command/result models at the application boundary.
- Keep lookup facts for commands separate from caller-facing queries when their responsibility or result shape differs. Add projections only for event- or state-driven read-model materialization.
- Keep global runtime configuration and selected starters in the runtime assembly module/package.
- Keep JDBC, mappers, and other persistence implementations in outer adapters. The runtime assembly package may construct those adapters; it must not own the SQL.
- Keep state-changing domain behavior in application code. An outbound adapter translates; it must not load an aggregate and choose its transition. A persistence adapter translates state and does not become a second use-case entry.
- Do not mix Hexagonal and Onion annotations in one ArchUnit analysis scope.
- Do not introduce CQRS, ports, or separate Maven modules for symmetry.

## Helper And Support Code Placement

Do not add a global `utils` package or Maven module. Classify Java helpers by responsibility and
dependency direction, then place them in the owning business capability where practical.

| Responsibility | Hexagonal placement | Onion placement | Prefer names such as |
|---|---|---|---|
| Domain concept, invariant, or calculation | `domain` | `domain` | `Money`, `SettlementPeriod`, `PricingPolicy` |
| Repeated use-case orchestration | `application.<capability>.support` | `application.<capability>.support` | `OrderCommandOperations`, `ExpenseClaimCommandSupport` |
| HTTP or message input mapping | matching primary adapter | `infrastructure.web` or `infrastructure.messaging` | `CreateOrderRequestMapper`, `MessagePayloadParser` |
| Persistence mapping or external client protocol | matching secondary adapter | `infrastructure.persistence` or `infrastructure.client` | `OrderDataConverter`, `PaymentGatewaySigner` |
| Spring, ORM, or runtime assembly support | runtime assembly or owning outer adapter | runtime assembly or owning `infrastructure` concern | `JacksonSupport`, `JpaTransactionSupport` |
| Framework-neutral, business-free support | narrowly named shared package only when justified | narrowly named shared package only when justified | `Utf8`, `Checks` |

Keep the optional shared package independent of Spring, ORM, HTTP, broker, and SDK types. It is not
an escape hatch for code with unclear ownership. In particular, do not move a domain rule into it
because multiple aggregates use it; model that rule as a domain concept or domain service instead.

## Domain Type Marker Preflight

Before adding or moving Java domain types, complete a project-local marker inventory:

1. Aggregate identifiers implement jMolecules `Identifier`.
2. Ordinary immutable domain values implement jFoundry `ValueObject`.
3. Aggregate roots extend `BaseAggregateRoot` when they record or persist domain events.
4. Aggregate-local child entities extend `BaseEntity` when local identity is explicit.
5. Domain facts implement jMolecules `DomainEvent`; use jFoundry `BaseDomainEvent` when event metadata and idempotency identity are required.
6. Record explicit exceptions for domain services, history records, enums, and other types that must not receive one of those markers.

Marker-based `ValueObjectRules` protect only classes that explicitly implement the marker. A project with no marked value objects can therefore produce a vacuous pass. Add a project-local marker coverage rule before relying on the framework rule set.

Read `references/upstream-documentation.md` for exact annotation semantics and architecture-rule entrypoints. Read `references/testing.md` after selecting the shape.
