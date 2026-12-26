---
name: using-flowkit
description: Guide AI agents and developers when adding or modifying FlowKit capabilities in a Java application. Use for capability shape selection (lightweight shared Flow runtime, administration console, fenced Redis session failover, or coexisting admin and frontend), Spring Boot runtime setup, reverse-proxy public path prefix rewriting, @FlowRoutePrototype AOT wiring, AdminModule declaration, permission and translation resources, production frontend anchors, identity ownership, shell and Aura zero-Lumo boundaries, session failover isolation, and administration page interaction. Re-invoke when selecting shapes, adding modules, adding or changing a business administration view or standalone @Route(autoLayout = false) view, changing identity strategy, enabling session failover, or modifying the default shell. Do not use for maintaining FlowKit internals.
---

# Using FlowKit

Use this skill for downstream applications that adopt FlowKit, not for changing FlowKit itself. It turns an already selected architecture into FlowKit capability decisions, runtime adapter setup, module declarations, session failover boundaries, and verification.

## Decision Flow

1. Identify the FlowKit release selected by the application build and confirm the target **application shape** (`references/first-use.md`): lightweight shared `runtime` only (standalone or embedded Flow frontend), single-replica `admin` console, multi-replica standalone frontend (`runtime` + `failover-redis`), or multi-replica `COEXIST` (admin + standalone/embedded frontend). Check the selected release's getting-started guide for Java requirements and tested runtime combinations.
2. Confirm the runtime. FlowKit currently supports Spring Boot as the only runtime; other runtimes (Helidon, Quarkus) are future adapters. Record an undecided runtime as a pending choice and do not block framework-neutral decisions.
3. For Spring Boot, read `references/spring-boot-runtime.md`. Keep the application's Spring Boot dependency management, check resolved versions and `@EnableVaadin` package discovery, use the `flowkit.*` namespace (including reverse-proxy `public-path-prefix` rewriting when behind a gateway), register constructor-injected standalone `@Route` views with `@FlowRoutePrototype` for Spring Boot AOT, and follow `references/production-anchor.md` for the production frontend plugin.
4. When `admin` capabilities are selected, confirm who owns identity (`references/identity.md`). FlowKit-owned IAM keeps FlowKit's accounts or external grants and system pages; resolve its database and sign-in from the selected release. Host-supplied identity implementations belong in outbound adapters; the composition root only wires them.
5. When `admin` capabilities are selected, read `references/module-declaration.md` and declare each business `AdminModule` bean with module ID, pages, permissions, icon keys, and bilingual translation bundles. Read `references/production-anchor.md` and subclass `AdminModuleViewAnchor`, adding one `@Uses` on that subclass for each dynamic view. When adding or changing a business administration view, read `references/page-interactions.md` and compose that view from the shared pattern for its workflow.
6. When deploying multiple replicas or running coexisting admin and frontend routes on the same origin, read `references/session-failover.md` for fenced Redis session failover, `SessionScopeMatcher` modes (`ALL`, `FRONTEND_ONLY`, `ADMIN_ONLY`, `COEXIST`), independent cookie isolation, `FlowBeanResolver`, stateful view serialization, sensitive-state safety, and built-in system view serializability checks.
7. Run the narrowest relevant Maven verification and return the FlowKit Implementation Guidance Result (`references/implementation-guidance-result.md`).

## Non-Negotiable Boundaries

- Select only the capability shape the application needs. Do not pull administration, Spring Security, JPA/Flyway, or IAM tables into a standalone Flow frontend, and do not pull Redis into a single-replica deployment.
- Do not copy or recreate the default shell, theme, system administration pages, or `AppShellConfigurator`. FlowKit owns them.
- Do not put `@Route` on a business administration view. FlowKit registers admin routes from `AdminModule` page metadata. Standalone or embedded business routes opt out of the admin shell with `@Route(autoLayout = false)`, use `@FlowRoutePrototype` (explicit Spring `prototype` scope) when constructor-injected under Spring Boot AOT, and stay isolated from the admin shell's styles and session; see `references/shell-boundaries.md` and `references/spring-boot-runtime.md`.
- Do not bypass the service-level permission check. Navigation visibility and route guards improve the experience; the authoritative boundary is in the application or platform use case.
- Do not add business-module CSS, register a stylesheet, mutate theme properties, or target Vaadin component internals from an administration module. Under Vaadin's Aura theme, never use Lumo tokens, utilities, or variants (`--lumo-*`, `LumoUtility`, `ButtonVariant.LUMO_*`, `RadioGroupVariant.LUMO_*`); use shared page patterns, Aura-native component variants, and `--vaadin-*` tokens only where custom styling is permitted.
- Keep stateful Flow views session-safe: mark injected services and cached read snapshots `transient`, re-resolve Spring beans through `FlowBeanResolver` and reload missing snapshots on demand after deserialization, and never store plaintext credentials or tokens in Vaadin component `StateNode` state; see `references/session-failover.md`.
- When admin and frontend routes coexist on the same host/domain, isolate cookies and Redis namespaces in `COEXIST` mode so they never collide on a shared `JSESSIONID`.
- Do not add `@Uses` for FlowKit's built-in system views. FlowKit owns those production anchors.
- Do not put `@Uses` on the Spring Boot application class. Flow does not visit that class while building the production bundle. Subclass `AdminModuleViewAnchor` instead.
- Do not partially replace the shell. A custom shell is an explicit complete replacement.
- Do not implement FlowKit identity or audit contracts in the composition root. Those are secondary adapters.
- Do not model host IAM tables as the host's aggregate repositories.

## Reference Routing

| Need | Read |
|---|---|
| First-use prompt, capability shape selection (`runtime`, `admin`, `failover-redis`, `COEXIST`), agent sequence, and when to ask | `references/first-use.md` |
| `AdminModule` declaration: ID, pages, permissions, translations | `references/module-declaration.md` |
| `@Uses` production frontend anchors (`AdminModuleViewAnchor`) and standalone `@Route` reachability | `references/production-anchor.md` |
| Identity ownership: FlowKit-owned IAM or host-supplied contracts | `references/identity.md` |
| Shell ownership, Aura zero-Lumo rule, full replacement, and coexisting standalone/embedded routes | `references/shell-boundaries.md` |
| Spring Boot runtime adapter, `flowkit.*` namespace, `public-path-prefix` rewriting, `@FlowRoutePrototype` AOT beans, and package discovery | `references/spring-boot-runtime.md` |
| Fenced Redis session failover, `SessionScopeMatcher`, cookie isolation, `FlowBeanResolver`, stateful view serialization, `StateNode` safety, and system view serializability | `references/session-failover.md` |
| Business administration view interaction and shared patterns | `references/page-interactions.md` |
| Result format, assumptions, migration, and unresolved choices | `references/implementation-guidance-result.md` |

Use the selected FlowKit release documentation as the source of truth for Maven coordinates, configuration properties, API signatures, and framework behavior. This skill deliberately does not maintain a dependency catalog or property reference for those versioned facts.
