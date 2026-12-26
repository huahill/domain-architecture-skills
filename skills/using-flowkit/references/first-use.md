# First Use Guide

## Minimal Prompt

Use this prompt when adding FlowKit to a Java application:

```text
Use $using-flowkit to add FlowKit capabilities to a Java application.
Base package: PACKAGE_NAME
Application shape: runtime | admin | runtime+failover-redis | coexist | undecided
Runtime: Spring Boot, undecided
Identity (when admin applies): FlowKit-owned, host-supplied, not-applicable, or undecided
```

## Choose The Application Shape First

FlowKit is a modular suite built around one consumer BOM and capability-scoped starters. Select
only the shape the application needs, then resolve the exact BOM and starter coordinates from the
selected FlowKit release's getting-started guide:

| Application shape | Capability selection | Dependency boundary |
|---|---|---|
| **Standalone or embedded Flow frontend (single replica)** | `runtime` only | Reverse-proxy `public-path-prefix` rewriting, `@FlowRoutePrototype` AOT support, and `FlowBeanResolver`; **zero** Admin shell, Spring Security, JPA/Flyway, IAM tables, or Redis |
| **Admin console (single replica)** | `admin` (includes `runtime`) | Default shell, Aura theme, `AdminModule` assembly, and system administration; **zero** Redis |
| **Standalone Flow frontend (multi-replica)** | `runtime` + `failover-redis` | Fenced Redis session failover (`ALL` or `FRONTEND_ONLY`); **zero** Admin shell, Spring Security, JPA/Flyway, or IAM tables |
| **Coexisting Admin + Frontend (multi-replica)** | `admin` + `failover-redis` in `COEXIST` mode | Serializable built-in system views plus scope-isolated cookies and Redis namespaces |

Reserved boundaries:

- Non-Spring runtimes (such as Helidon or Quarkus) are future adapters, not shipped starters; do
  not assume Spring Boot starters work outside Spring Boot.
- Host-managed JDBC IAM is an explicit opt-in adapter documented in the selected release for hosts
  that own their database migrations instead of using default JPA IAM.

## Agent Sequence

The agent should:

1. Confirm the base package, target application shape (`runtime`, `admin`, `runtime+failover-redis`,
   or `coexist`), and check the application's Java version against the selected FlowKit release.
2. Resolve the runtime. Spring Boot is currently the only supported runtime. For an undecided
   runtime, proceed with framework-neutral module or view planning and record the pending adapter
   choice.
3. For Spring Boot, use `spring-boot-runtime.md` to check compatibility, `@EnableVaadin` discovery,
   reverse-proxy `public-path-prefix` rewriting, and `@FlowRoutePrototype` AOT wiring. Follow the
   selected release's getting-started guide for dependencies and `production-anchor.md` for the
   production frontend plugin.
4. When `admin` is selected, resolve identity ownership (`identity.md`). FlowKit-owned IAM uses the
   selected release's database and sign-in setup. When identity is host-supplied, implement FlowKit
   identity contracts as outbound adapters and wire them from the composition root.
5. When `admin` is selected, declare each business `AdminModule` bean (`module-declaration.md`),
   implement each business administration view from `page-interactions.md`, and subclass
   `AdminModuleViewAnchor` with one `@Uses` per dynamic view (`production-anchor.md`). Do not put
   `@Uses` on the Spring Boot application class.
6. When standalone or embedded routes use `@Route(autoLayout = false)`, follow `shell-boundaries.md`
   for style and Aura zero-Lumo isolation, `spring-boot-runtime.md` for `@FlowRoutePrototype`, and
   `production-anchor.md` for production bundle reachability.
7. When `failover-redis` or coexisting admin + frontend routes apply, follow `session-failover.md`
   for `SessionScopeMatcher`, independent cookie isolation, `FlowBeanResolver`, stateful view
   serialization, and `StateNode` safety.
8. Run Maven verification.

## Architecture-Neutral Defaults

Use these defaults when the user asks for scaffolding and the choice is independent of architecture:

- A Java version supported by the selected FlowKit release
- Spring Boot runtime (the only currently supported runtime)
- Single-replica `admin` when an internal administration console is requested, or `runtime` only
  when only a standalone/embedded Flow frontend is requested
- Fenced Redis failover disabled unless multi-replica HA is explicitly needed
- FlowKit-owned IAM (when `admin` is selected), using the selected release's default sign-in and
  database, with no additional external sign-in unless explicitly requested
- Aura appearance as shipped by FlowKit, with no business-module CSS

## When To Ask Before Proceeding

Ask before continuing when:

- The base package is unknown.
- The application shape (`runtime` vs. `admin`, single-replica vs. multi-replica `failover-redis`
  or `COEXIST`) is unclear and changes required dependencies or session boundaries.
- `admin` is selected, the identity owner is unknown, and database setup depends on it.
- The user requests external sign-in but does not identify the provider configuration.
- A full shell replacement is implied but the user has not confirmed it.
