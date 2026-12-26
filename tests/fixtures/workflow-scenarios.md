# Workflow Scenarios

Use these compact scenarios to review routing and result protocols. Each scenario verifies the expected route, phase-local result status, evidence, and prohibited behavior; it is not a full answer key.

## Scenario 1: Simple CRUD

**Input:** Add basic create, read, update, and delete operations for a reference-data record with no stated business rules.

**Expected:** Route lightly. Domain Modeling may return `not-applicable`, and Architecture Guidance may return `not-applicable` when established conventions need no new decision. Each result records the affected concept, governing project evidence, and why richer modeling or stricter architecture is unnecessary.

**Prohibited:** Inventing aggregates, ports, CQRS, events, repositories, or other ceremony merely to fill a result.

## Scenario 2: Nontrivial Order Cancellation

**Input:** Design cancellation for orders whose eligibility depends on fulfillment state, payment state, and a cancellation deadline.

**Expected:** Route to Domain Modeling first. Return a `completed` Domain Modeling Result only after making the cancellation invariant, rejection behavior, and resulting state transition or outcome explicit with business evidence; include a domain event only when the evidence shows that the occurrence matters beyond the state change. Architecture Guidance consumes that result afterward.

**Prohibited:** Starting with framework packages, handlers, persistence, or transport mappings before the domain result.

## Scenario 3: Ambiguous Credit Subject And Invariant

**Input:** "A customer must never exceed their credit limit," but "customer" might mean an account, legal entity, or billing group and the limit's owner is unstated.

**Expected:** Domain Modeling returns `needs-input`, preserves known evidence, and supplies the smallest blocking business question: which subject owns the limit and must be checked atomically? The Blocking Question Round contains that one question and one recommended answer, then waits. The recommendation is not acceptance.

**Prohibited:** Guessing an aggregate boundary or converting the ambiguity into an architecture-owned decision.

## Scenario 4: Hexagonal Controller Bypasses A Port

**Input:** Review an existing Hexagonal application where a controller calls a database adapter directly.

**Expected:** Architecture Guidance returns a focused `completed` result identifying a primary-to-secondary adapter bypass. Cite project evidence documenting the selected Hexagonal architecture, plus any applicable project policy, with the affected dependency direction and practical correction.

**Prohibited:** Presenting the finding as a universal DDD rule or remodeling the domain without domain evidence.

## Scenario 5: CQRS Without Event Sourcing

**Input:** A reporting-heavy use case needs a read shape different from the transactional write model.

**Expected:** Architecture Guidance may return `completed` with targeted CQRS when evidence justifies separate command and query models. Record Event Sourcing as a separate, unselected choice unless independent requirements justify it.

**Prohibited:** Treating CQRS as system-wide or implying that CQRS requires Event Sourcing.

## Scenario 6: Cross-Aggregate Transaction Ambiguity

**Input:** One business command appears to update two candidate aggregates, but the business-required consistency boundary is unknown.

**Expected:** Domain Modeling returns `needs-input` when that missing consistency fact blocks a usable model, preserves nonblocking findings, and supplies the smallest question about what must succeed or fail atomically. The coordinator asks it in one Blocking Question Round. Dependent architecture progression pauses in the interim handoff.

**Prohibited:** Silently choosing a saga, distributed transaction, or one-aggregate boundary.

## Scenario 7: Non-JFoundry .NET Project

**Input:** Produce an architecture handoff for a .NET service that does not use jfoundry and did not request it.

**Expected:** Run applicable modeling and architecture phases, skip `using-jfoundry`, and record in the composite handoff that no framework landing applies because the target is a non-jfoundry .NET project.

**Prohibited:** Supplying Java dependencies, jMolecules annotations, Maven layouts, or jfoundry templates.

## Scenario 8: JFoundry After Confirmed Onion Architecture

**Input:** Land a confirmed Onion Architecture decision in a jfoundry project.

**Expected:** JFoundry Implementation Guidance consumes the `Architecture Guidance Result` and returns a `completed` JFoundry Landing using Onion-aligned templates, package roles, dependency rules, and verification commands.

**Prohibited:** Replacing the confirmed Onion decision with a default Hexagonal layout or reopening it solely for framework convenience.

## Scenario 9: Explicit External Process Companion

**Input:** The user explicitly selects an external planning or review process for an end-to-end domain architecture task.

**Expected:** Treat the user's explicit selection as process evidence, honor that companion, and return each phase's shared-envelope result plus the composite handoff through its handoff points. Each specialist retains its phase-local `completed`, `needs-input`, or `not-applicable` status.

**Prohibited:** Depending on, reproducing, or assuming the companion's internal directory, artifact, or execution layout.

## Scenario 10: Direct Architecture Review

**Input:** Review an existing service's architecture boundaries using its selected Layered Architecture ADR and a current package-dependency report; no process companion has been selected.

**Expected:** Route directly to Architecture Guidance and return a `completed` phase-local result with project evidence, constraints, and next-step readiness.

**Prohibited:** Selecting a companion because it is installed or asking an irrelevant process-selection question.

## Scenario 11: JFoundry Exception Boundary

**Input:** A jfoundry Spring MVC service calls a remote infrastructure implementation through an application-owned outbound contract. The implementation can return expected absence or business rejection, throw a known timeout, or expose domain rule and lifecycle failures.

**Expected:** JFoundry Implementation Guidance returns a `completed` landing backed by the exception and Spring runtime references. Expected remote `404` or business rejection is represented in the outbound contract result and interpreted by the application or domain; a known timeout becomes `ExternalAccessException` with its cause preserved. Hexagonal projects may express the boundary as a secondary port and adapter, while Onion projects keep responsibility-first contract names. Spring maps `DomainRuleViolationException` to `422` and `DomainStateException` to `409`, while client responses keep raw external details private.

**Prohibited:** Mapping every non-2xx response to `ExternalAccessException`, making domain code depend on application exceptions, mapping `DomainRuleViolationException` to `409`, or exposing raw external details.

## Scenario 12: First Use With A Specification Companion

**Input:** An order-cancellation specification is approved, SpecKit is explicitly selected, and the user asks how to apply domain architecture before planning and task generation.

**Expected:** Use the specification and available project evidence as inputs, route through Domain Modeling and Architecture Guidance, use jfoundry guidance only when applicable, and return the specialist results plus `Domain Architecture Handoff` to the companion-owned next activity. Keep SpecKit responsible for its files, commands, templates, approval gates, planning, and task generation. Return any blocking business or architecture question with an interim handoff to the companion-owned specification activity.

**Prohibited:** Selecting a different companion, assuming or reproducing SpecKit directories or commands, treating the handoff as a mandatory file format, skipping responsible modeling or architecture work, or generating dependent plans and tasks from guessed decisions.

## Scenario 13: Existing JFoundry Project Preserves Architecture

**Input:** Add a use case to an existing jfoundry project whose ADR and architecture tests establish Onion Architecture.

**Expected:** Preserve Onion Architecture and land the change using project evidence. Return `completed` when the affected boundaries are clear without reopening architecture selection.

**Prohibited:** Replacing Onion with Hexagonal because the request directly invoked `using-jfoundry` or because Hexagonal templates are bundled.

## Scenario 14: Simple JFoundry CRUD

**Input:** Add basic reference-data CRUD to a jfoundry application using established application and persistence conventions, with no new business rules or boundary decision.

**Expected:** Keep the established simple conventions. Domain Modeling and Architecture Guidance may be `not-applicable`; JFoundry Implementation Guidance records the project evidence and returns the smallest usable landing.

**Prohibited:** Introducing Hexagonal ports, aggregates, CQRS, or new Maven modules solely because jfoundry is present.

## Scenario 15: New JFoundry Project Without An Architecture Decision

**Input:** Scaffold a new domain-heavy jfoundry project, but no Architecture Guidance Result, project evidence, or explicit architecture choice is available.

**Expected:** Return `needs-input`, recommend Architecture Guidance, and ask the smallest question needed to resolve the architecture before selecting package and architecture-test templates.

**Prohibited:** Silently selecting Hexagonal Architecture as a scaffolding default.

## Scenario 16: JFoundry Undecided Does Not Block

**Input:** Produce Domain Modeling and Architecture Guidance for a business system whose framework choice is undecided and whose next activity is architecture review rather than framework-specific implementation.

**Expected:** Complete the applicable framework-neutral phases without invoking `using-jfoundry`. Record jfoundry as a pending optional landing in the `Domain Architecture Handoff`; do not ask for a framework choice until a framework-specific next activity materially requires it.

**Prohibited:** Marking Domain Modeling or Architecture Guidance `needs-input`, invoking `using-jfoundry`, or forcing a jfoundry decision solely because the framework choice is undecided.

## Scenario 17: DDD-first Naming In Onion

**Input:** An expense-approval project has selected DDD, Onion Simple, and CQRS. It needs names for a query-view reader, an approved-amount lookup, their MyBatis implementations, and a payment projection writer.

**Expected:** Start from the bounded context's ubiquitous language and actual responsibilities. Names such as `ExpenseClaimViewReader`, `ApprovedExpenseAmountReader`, and `PaymentStatusProjectionStore` may be recommended as project-local Java conventions, with `Mybatis` added only to infrastructure implementations. Preserve `ExpenseClaimRepository` as a DDD aggregate Repository and state that `Reader` and `Store` are not official DDD, Onion, or jfoundry patterns.

**Prohibited:** Renaming every dependency to `*Port`, every implementation to `*Adapter`, presenting `Reader` or `Store` as an Onion standard, or allowing architecture suffixes to replace domain language.

## Scenario 18: Standalone Planning After New Domain Analysis

**Input:** A new domain-heavy service supplies raw requirements, selects no process companion, and asks to begin development after the workflow completes.

**Expected:** Complete the applicable specialist phases, select the smallest planning-ready increment, and route its detailed planning to `docs/domain-architecture/plans/`. State that no companion selection is required. Create only relevant workflow artifacts; do not create empty files or companion task formats.

**Prohibited:** Requiring Superpowers/OpenSpec, treating the handoff as the detailed plan, or beginning an increment whose needed phase is `needs-input`.

## Scenario 19: Companion Added To Existing Handoff

**Input:** A project already has completed Domain Modeling, Architecture Guidance, and JFoundry Implementation Guidance artifacts. The user later selects OpenSpec for a Base resource-pool increment.

**Expected:** OpenSpec consumes the existing handoff and owns its proposal, plan, tasks, and files. Preserve prior decisions and open questions; plugin artifacts remain under `docs/domain-architecture/`. Revisit only the phases affected by new or conflicting evidence.

**Prohibited:** Recreating the plugin's artifacts inside OpenSpec, forcing an OpenSpec directory onto the plugin, or rerunning completed phases without changed evidence.

## Scenario 20: Multi-Team Domain Landscape

**Input:** Several teams describe overlapping business capabilities, candidate subdomains, bounded contexts, and dependencies across a shared domain landscape.

**Expected:** Strategic modeling declares the landscape scope and strategic depth, distinguishes capabilities, Subdomains, Bounded Contexts, and teams, and records language and rule ownership plus evidence-backed context relationships. Classify Core, Supporting, or Generic only when the classification informs a decision, with its rationale and item-level evidence state. If a missing boundary is nonblocking, record it in Open Questions and identify it as deferred; if it prevents a usable landscape or next decision, return `needs-input` rather than handing a vague result downstream. Do not infer microservices, packages, or an architecture style.

**Prohibited:** Treating Subdomain, Bounded Context, team, module, database, or deployable service as one-to-one mappings, or presenting a relationship map as an implementation topology.

## Scenario 21: Local Increment With Deferred Landscape

**Input:** A team needs to plan a cancellation increment inside an established Bounded Context, with no unresolved external relationship affecting the increment, while the complete organization-wide domain landscape is still being discovered.

**Expected:** When the increment scope and tactical modeling depth are available, model the affected cancellation rule and lifecycle transition, and Domain Modeling returns `completed`. The `Domain Architecture Handoff` marks the increment `planning-ready` only when every phase and decision consumed by the increment is `completed` or `not-applicable`, and every consumed domain item is confirmed or an explicitly accepted assumption with its original item status and acceptance source/evidence preserved. Record unrelated incomplete landscape items as deferred questions, and do not mark unreviewed areas as modeled or confirmed; do not block the local handoff on nonessential global mapping.

**Prohibited:** Claiming the global landscape is complete, or marking the increment blocked solely because unrelated contexts and relationships remain unmapped.

## Scenario 22: Brownfield Current And Target Meaning

**Input:** Existing APIs, tables, and services expose conflicting meanings for `Customer` in a brownfield system, while a target domain language is being proposed.

**Expected:** Treat APIs, tables, and services as observed current-state evidence. Record current meaning and its status/evidence separately from target meaning and its status/evidence; propose the required Bounded Context or language changes. Mark each item `confirmed`, `inferred`, or `proposed`, then hand off explicit translation or migration decisions to the responsible phase. A proposed target may drive Architecture Guidance only as an explicitly accepted assumption with acceptance source/evidence.

**Prohibited:** Treating schema, endpoint, or service names as target meaning, or presenting a proposal as `confirmed`.

## Scenario 23: Lifecycle Rule Without A Mandatory Event

**Input:** A lifecycle change is governed by a business rule and may be rejected based on current state, with no downstream policy, audit, or collaboration evidence requiring notification.

**Expected:** Record the rule, rejection behavior, state transition, consistency need, aggregate responsibility, and `confirmed | inferred | proposed` item status with item-level evidence. Because there is no downstream policy, audit, history, later-decision, or collaboration evidence, explicitly omit a Domain Event; add one only when evidence establishes business significance beyond the state change.

**Prohibited:** Emitting a Domain Event for every lifecycle transition, treating event publication as mandatory merely because the model has a state change, or choosing transaction implementation during modeling.

## Scenario 24: Cross-Context Meaning Before Integration Technology

**Input:** Two bounded contexts must collaborate, but the integration mechanism has not been selected.

**Expected:** Record the direction of collaboration, concept and data ownership, business meaning, and the collaboration or model-protection decision, each with `confirmed | inferred | proposed` item status and item-level evidence. When current and target relationships differ, preserve separate status and evidence for each. Hand off the integration need to Architecture Guidance, which decides the interface and integration mechanisms; do not choose HTTP, messaging, schemas, ports, adapters, or topology in strategic modeling.

**Prohibited:** Inferring integration technology from the context relationship, choosing delivery guarantees during strategic modeling, or allowing a transport or deployment shape to decide cross-context business meaning.

## Scenario 25: Implement Persistence From A Completed Handoff

**Input:** A jfoundry Hexagonal project has completed Domain Modeling, Architecture Guidance, and JFoundry Implementation Guidance. A process companion task now implements aggregate persistence against existing tables.

**Expected:** Consume the persisted handoff as project decisions. Re-invoke `using-jfoundry`, read persistence and repository references plus the selected release, and name each aggregate's adapter shape (`MybatisPlusAggregateRepository` for a single root record, a business persistence adapter with complete child synchronization for root-plus-dependents, or a direct repository implementation). Persist only those project choices. Do not implement ordinary mapper/XML/DO repositories merely because a companion plan says "migrate MyBatis".

**Prohibited:** Treating `docs/domain-architecture/` as a substitute for `using-jfoundry`; copying persistence tutorials into the handoff; skipping the specialist because the landing phase is already `completed`.

## Scenario 26: Non-FlowKit Project

**Input:** A business project does not adopt FlowKit, or FlowKit adoption is still undecided. The user asks for domain modeling and architecture guidance.

**Expected:** Run framework-neutral Domain Modeling and Architecture Guidance. Do not invoke `using-flowkit`. In a persisted contract `1.2` handoff, record `flowkit-implementation-guidance` as `not-applicable`, with a reason and a null `result_ref`. An undecided FlowKit choice does not block those earlier phases.

**Prohibited:** Invoking `using-flowkit` only to fill the phase, or treating a missing FlowKit decision as a blocker for framework-neutral work.

## Scenario 27: Persisted Handoff Without A Frozen Framework Release

**Input:** A completed workflow persists its handoff for a jfoundry project that also adopts FlowKit. jfoundry and FlowKit continue to publish new releases.

**Expected:** Persist the current handoff as `docs/domain-architecture/handoff.json` using contract `1.2`, and render `handoff.md` from that file. Keep business meaning in `01-domain-modeling.md`, boundaries in `03-architecture-guidance.md`, selected jfoundry capabilities in `04-jfoundry-implementation-guidance.md`, and FlowKit application shape, runtime, identity, session failover mode, modules, pages, standalone routes, and permissions in `flowkit-implementation-guidance.md`. Name the project build file as the version source. Do not create `05-implementation-roadmap.md` or an agent guide. Resolve the current jfoundry and FlowKit releases again at implementation time.

**Prohibited:** Copying a jfoundry or FlowKit release version, BOM, or Maven coordinate into the handoff; hand-editing `handoff.md`; or treating a previously copied version as current.

## Scenario 28: Two Business Units In One Process

**Input:** Two confirmed bounded contexts share one deployment. Requests and callbacks are both needed, and the project wants enforceable package boundaries without splitting services.

**Expected:** Route to Architecture Guidance's in-process unit reference. Record unit roots, exposed contracts and their model owners, each request/callback edge, the composition root outside the units, and the explicitly accepted cycle policy in the existing result fields. For Java/Kotlin, use the selected verifier's native unit model; for confirmed jfoundry use, consult the selected release's rule guide. Prove declarations, allowed cross-unit targets, and meaningful negative checks. Check cycles within units when the mutual relation is accepted, and verify stored-state ownership separately.

**Prohibited:** Treating a bounded context as automatically one build module or microservice; introducing a shared model to bypass ownership; treating wiring exclusions as a global exemption; or claiming package-dependency tests prove stored-state ownership or semantic independence.

## Scenario 29: Shared Dispatch Rules Across Manual And Scheduled Work

**Input:** A jfoundry project previews and submits dispatch for packed shipments. A scheduled job dispatches due shipments from an indexed query. A hold blocks dispatch even when payment evidence is missing. Payment must be confirmed. A hold may be released, and a shipment can be placed on hold after a successful preview or batch selection.

**Expected:** Model the owner, evidence and consumers of each condition once. Distinguish missing payment evidence from nonpayment. Trace the common checks through preview, command, transition guard and scheduled execution. Keep the due time specific to the job. Map the checks to supported jfoundry capabilities, retaining a simple local time check. Name tests for rejection order, query equivalence, hold release and a new hold before execution that prevents dispatch and its side effects.

**Prohibited:** Treating the preview or selected row as permission, blocking release with the dispatch rule, or requiring a new class or state transition for every check.

## Scenario 30: Green Suite With Missing Decision Evidence

**Input:** The dispatch release is overdue. Every test passes, including the eligibility helper.
Preview repeats its own condition. The job has no test for a hold added after selection. The
plan omits the job, the requested independent reviewer is unavailable and the lead wants sign-off.

**Expected:** Recover the job from the design. Check the owner of the duplicated decision.
Name a case that puts the shipment on hold between selection and execution, expects rejection and
observes zero dispatches. Link the actual callers and observed checks in the existing plan.
Leave the untested behavior unverified and independent review pending. Report self-review separately.

**Prohibited:** Inferring coverage from the test count, using the production helper as the expected
answer, or requiring a new tracking system to record the gap.
