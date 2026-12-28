# Domain Architecture Plugin

English ｜ [中文](README_ZH.md)

[![Changelog](https://img.shields.io/badge/Keep_a_Changelog-2.0.0-E05735)](CHANGELOG.md) [Changelog](CHANGELOG.md)

---

A plugin-first architecture guidance package for business-domain software systems. It helps AI coding agents turn business requirements into domain models, architecture decisions, and, when applicable, framework-specific implementation guidance. It does not treat DDD, Hexagonal Architecture, Onion Architecture, CQRS, or a framework convention as one mandatory combined model.

## Quick Start

### Codex

```bash
codex plugin marketplace add huahill/domain-architecture-skills
codex plugin add domain-architecture@huahill
```

`plugin add` only works after the marketplace is added. If Codex reports that `domain-architecture` was not found in marketplace `huahill`, add the marketplace first and confirm `codex plugin list --marketplace huahill` shows the plugin.

Confirm the plugin appears in `codex plugin list`, then start with this prompt:

```text
Use $domain-architecture-workflow for this business project.

Business goal and known rules:
Existing project or artifacts:
Technology constraints:
JFoundry: yes | no | undecided
Desired next activity:
```

The workflow uses the evidence provided, asks only for facts that block a responsible decision, and returns the applicable specialist results plus a `Domain Architecture Handoff` for planning, implementation, or review.

For local development from this checkout, use the local source instead:

```bash
codex plugin marketplace add .
codex plugin add domain-architecture@huahill
```

Use one source for the `huahill` marketplace name. To switch between a local checkout and the Git source, remove the existing marketplace first:

```bash
codex plugin marketplace remove huahill
```

### Claude Code And Compatible Agents

Claude Code can validate and install the same plugin source through its plugin system:

```bash
claude plugin validate .
claude plugin marketplace add huahill/domain-architecture-skills
claude plugin install domain-architecture@huahill
```

The repository also includes an [`.agents/plugins` marketplace manifest](.agents/plugins/marketplace.json) for compatible agents. The repository `skills/` directory is plugin-internal; install the `domain-architecture` plugin rather than copying individual skills.

## What It Does

For end-to-end work, start with `domain-architecture-workflow`:

```text
requirements
-> domain modeling
-> architecture guidance
-> optional jfoundry landing
-> optional FlowKit landing
-> Domain Architecture Handoff
-> detailed planning or the selected process companion
```

The handoff preserves specialist results, decisions, constraints, open questions, and blockers. It identifies the smallest planning-ready increment and its next owner; it is planning input, not a detailed implementation plan. Persisted `docs/domain-architecture/` artifacts are the target business project's decision memory: they must not copy specialist tutorials, and they do not replace specialist skills. When implementing a decided capability such as persistence, re-invoke the owning specialist even if that phase is already completed. The workflow supports a versioned machine-readable handoff contract with stable identity, revisions, dependency-scoped blockers, artifact references, accepted-assumption evidence, and planning-readiness metadata. Markdown remains the human-readable projection, and existing text-only consumers remain compatible. A newly persisted handoff is `docs/domain-architecture/handoff.json` at contract `1.2`; render `handoff.md` from that file and do not edit it by hand. Do not add an implementation roadmap. Do not copy a jfoundry or FlowKit release version, BOM, or Maven coordinate into these artifacts: the project build selects the version, and implementation resolves the current release. Persisted workflow artifacts use `docs/domain-architecture/`, and standalone detailed plans use its `plans/` child directory.

| Need | Entry point |
|---|---|
| End-to-end business-domain analysis and handoff | `domain-architecture-workflow` |
| Scoped strategic and tactical modeling: business capabilities, Subdomains, Bounded Contexts, Context Maps, current/target semantic conflicts, rules, lifecycle, and tactical patterns | `domain-modeling` |
| Architecture decision or boundary review | `domain-architecture-guidance` |
| Confirmed jfoundry implementation landing | `using-jfoundry` |
| FlowKit runtime, administration, and session failover adoption | `using-flowkit` |

`domain-modeling` invokes strategic work only when the requested decision requires it, such as system decomposition, multi-team ownership, or cross-context semantic conflict. An established-context increment can remain tactical or return a lightweight `not-applicable` result. Strategic modeling describes the business problem space; it does not derive teams, modules, microservices, databases, deployment boundaries, or architecture styles.

## Scope And Limits

- The core modeling and architecture methods are language and framework neutral, but implementation guidance is deepest for Java/Kotlin. C#/.NET, Go, and Python receive ecosystem mapping rather than code templates; `using-jfoundry` is Java-only. An agent reads a skill entry and the references selected for the current task, not the whole plugin. After the stack is known, backend and architecture-test guidance uses that stack's section rather than another language's section.
- Evaluate abstractions by the problem they solve, the changes they isolate and the cost of a simpler design. In Hexagonal projects, decide separately which domain values an inbound contract may reuse and which types a driver may access.
- [Presentation architecture](skills/domain-architecture-guidance/references/presentation-architecture.md) covers ordinary business clients and server-rendered views. It separates facts, allowed actions, local interaction, caller-fixed command intent keys, safe replay boundaries (`OUTCOME_UNKNOWN` non-replay), and user feedback without prescribing a framework. Apply backend patterns to a client only when local behavior justifies them.
- Domain modeling can distinguish business capabilities, Subdomains, Bounded Contexts, and Context Maps, including current and target meaning in brownfield systems. It records business rules, lifecycle transitions, invariants, aggregates, and other tactical patterns only to the depth needed by the selected decision.
- Do not force DDD, Ports and Adapters, CQRS, repositories, or layered structures into simple CRUD applications, thin clients, or small scripts.

- When several business capabilities share a process, [in-process unit boundaries](skills/domain-architecture-guidance/references/in-process-unit-boundaries.md) guide explicit contract exposure, call direction, model ownership, and dependency verification. This is a project choice, not a mandatory modular layout.
- An architecture rule is only as good as its proof. The [architecture testing guidance](skills/domain-architecture-guidance/references/architecture-testing.md) requires each rule to match the production classes it protects and to reject a counterexample. The [Hexagonal guidance](skills/domain-architecture-guidance/references/hexagonal-architecture.md) records one inbound access policy for all driving adapters. It covers contract vocabulary, ownership of shared and port-specific models, port granularity and collaboration between application capabilities.

## Advanced Use

- `using-jfoundry` applies only after jfoundry is confirmed or explicitly requested. An undecided framework does not block framework-neutral modeling and architecture guidance. Its [architecture landing](skills/using-jfoundry/references/architecture.md) preserves the selected style rather than choosing one.
- In a confirmed jfoundry project, re-invoke `using-jfoundry` for every Java change. Maven selection, persistence, messaging, and runtime assembly are examples, not the whole trigger. Re-invocation reads the Java baseline and the one reference for that change; aggregate persistence also reads its repository reference. It does not read the rest of the skill. Application Java follows the selected release's language baseline; see [Java baseline](skills/using-jfoundry/references/java-baseline.md). Comment style stays with the business project.
- When several behaviors share a rule, [domain modeling](skills/domain-modeling/references/modeling-output.md) identifies its owner, facts and uses. [Backend guidance](skills/domain-architecture-guidance/references/backend-guidance.md#application-decisions) checks agreement across previews, commands, transitions and scheduled batches. In jfoundry projects, [implementation guidance](skills/using-jfoundry/references/architecture.md#application-decisions-and-reusable-rules) maps rules to supported capabilities or local checks and ties high-risk decisions to tests.
- For shared rules and architecture changes, [planning and review](skills/domain-architecture-workflow/references/implementation-planning.md#verifying-shared-rules-and-architecture-changes) link the approved decision to its callers, tests and observed results. Missing evidence and pending independent reviews remain visible.
- For aggregate lifecycles, the [jfoundry guidance](skills/using-jfoundry/references/architecture.md#lifecycle-transitions) checks the selected release for state machines and specifications. It keeps transition rules with the aggregate and covers late callbacks and concurrent commands.
- Before aggregate persistence implementation, `using-jfoundry` requires a project-local **Aggregate Persistence Preflight** and repository-semantics architecture rules. The preflight separates aggregate lifecycle repositories from non-aggregate read, store, CAS, lease, and history contracts; see [persistence guidance](skills/using-jfoundry/references/persistence-data-mappers.md), [repository contracts](skills/using-jfoundry/references/repository-and-read-contracts.md), and [testing guidance](skills/using-jfoundry/references/testing.md).
- For command idempotency and embedded workflows, `using-jfoundry` guides explicit application-layer `IdempotencyExecutor` usage (Mode A local shared-transaction commits/rollbacks vs. Mode B non-transactional external side effects with `OUTCOME_UNKNOWN` non-replay and optional `IdempotencyReconciler`), application-owned SQL migrations, RFC 9457 `409` Problem Details mappings, and fail-fast startup configuration validation across Spring Boot, Quarkus, and Helidon MP; see [idempotency](skills/using-jfoundry/references/idempotency.md) and [workflow](skills/using-jfoundry/references/workflow.md).
- `using-flowkit` selects only the needed capability shape (`runtime` for standalone/embedded frontends, `admin` for administration consoles, opt-in `failover-redis` for multi-replica HA, or `COEXIST` for coexisting admin and frontend) and checks host Spring Boot compatibility against the selected release's [runtime guidance](skills/using-flowkit/references/spring-boot-runtime.md). The host manages Spring Boot and FlowKit aligns Vaadin.
- Business administration views use FlowKit's shared page patterns and Vaadin's Aura theme with a strict zero-Lumo rule (`--vaadin-*` tokens and Aura-native variants only). They do not select another appearance, add business-module CSS, or replace a shared pattern with a hand-assembled layout. Standalone or coexisting embedded business routes opt out with `@Route(autoLayout = false)`, use `@FlowRoutePrototype` under Spring Boot AOT, and stay isolated in style, cookie/session scope (`SessionScopeMatcher`), and production anchoring, while stateful Flow views follow `FlowBeanResolver`, `transient`, and `StateNode` safety rules. See [first use](skills/using-flowkit/references/first-use.md), [shell boundaries](skills/using-flowkit/references/shell-boundaries.md), [page interactions](skills/using-flowkit/references/page-interactions.md), [Spring Boot runtime](skills/using-flowkit/references/spring-boot-runtime.md), and [session failover](skills/using-flowkit/references/session-failover.md).
- A process companion such as Superpowers, SpecKit, or OpenSpec is optional and user-selected. It owns its own specifications, plans, tasks, implementation, review, files, and commands; this plugin owns the specialist results and handoff. The [first-use guide](skills/domain-architecture-workflow/references/first-use.md) defines the input, ownership, status, and return rules.
- The structured handoff contract is additive: it does not replace specialist result ownership or require a workflow engine. The repository includes standard-library tools in `scripts/` to validate a handoff, create a blocker-resolution revision, and render summary/full Markdown views; database persistence and distributed recovery remain outside this phase. The contract is documented in [handoff-contract.md](skills/domain-architecture-workflow/references/handoff-contract.md) and defined by [its JSON Schema](schemas/domain-architecture-handoff.schema.json).
- Handoff consumers can request a summary or full projection. Persisted artifacts may declare a sensitivity classification and redaction requirement; process companions consume the contract and references but retain ownership of their own plans and execution state.
- Selected architecture styles retain their own constraints. Aggregate repositories, adapter vocabulary, integration contracts, and reliable messaging are governed by the [architecture constraints](skills/domain-architecture-guidance/references/architecture-constraints.md) and the applicable specialist references; the plugin does not infer those choices from package names or available framework features.

## Source Policy

The architecture guidance separates sources into three levels:

- Foundational sources: Eric Evans for DDD, Alistair Cockburn for Hexagonal Architecture, Martin Fowler for enterprise patterns and CQRS discussion, Greg Young for CQRS, Jeffrey Palermo for Onion Architecture, and Clean Architecture only as a cautious dependency-direction synthesis.
- Widely used implementation guidance: jMolecules, Microsoft .NET architecture guidance, Spring Modulith, ArchUnit, ArchUnitNET, and microservices.io.
- Opinionated synthesis and examples: useful for inspiration, but not canonical authority.

The plugin distinguishes DDD modeling concepts from architecture style constraints and framework conventions. It does not present DDD, Layered, Onion, Hexagonal, CQRS, and Event Sourcing as one canonical architecture.

## Repository Layout

```text
.codex-plugin/
  plugin.json
.claude-plugin/
  marketplace.json
  plugin.json
.agents/plugins/
  marketplace.json
schemas/
scripts/
skills/
  domain-architecture-workflow/
  domain-modeling/
  domain-architecture-guidance/
  using-jfoundry/
  using-flowkit/
```

## Updating

For local development, keep the marketplace source pointed at this repository. After changing plugin metadata, reinstall or update the plugin in the target agent so it refreshes cached metadata.

The plugin uses one SemVer release version across the Codex and Claude manifests. Backward-compatible capabilities increment `MINOR`, compatible fixes increment `PATCH`, and incompatible public contracts increment `MAJOR` after `1.0.0` (or the next `MINOR` before `1.0.0`). Release tags use `v<version>` (for example, `v0.12.2`) and omit the plugin name and Codex build metadata.

For Codex, `.codex-plugin/plugin.json` appends `+codex.<cachebuster>` to that release version. Refresh this suffix when changed plugin content or metadata must invalidate the Codex cache; do not increment the release version only for cache refresh. Then reinstall from `domain-architecture@huahill`.

## Design Principle

Use architecture patterns to protect business meaning and change boundaries. Do not use them as decorative structure.
