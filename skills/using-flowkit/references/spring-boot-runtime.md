# Spring Boot Runtime Adapter

Spring Boot is currently the only supported runtime for FlowKit. This reference covers
the adapter-specific setup for the shared `runtime` capability and the `admin` capability.
For exact Maven coordinates, property keys, default values, and auto-configuration behavior,
use the selected FlowKit release documentation as the source of truth.

## Dependency Ownership And Compatibility

The application owns Spring Boot and its dependency management. Keep the host's
parent or dependency management in charge of Spring Framework and Spring Security.
Use the selected release's getting-started guide to import FlowKit dependency
management and add only the capability starters matching the chosen shape (`runtime`,
`admin`, and opt-in `failover-redis`; see `first-use.md`). Let FlowKit align Vaadin.
Avoid copying the Boot version from FlowKit's build or pinning individual Spring
libraries to match it.

Compare the host's resolved dependencies with the compatibility matrix for that
release, when available. Treat an unlisted combination as untested. A passing
startup check covers only the features exercised. Verify startup and the host's
affected workflows, especially after dependency overrides. Route optional
development dependencies to the same guide and production builds to
`production-anchor.md`.

## Vaadin Package Discovery

FlowKit registers its default shell and system view packages for Vaadin discovery when
`admin` is selected. If the application declares `@EnableVaadin` explicitly, that
declaration replaces the default scan roots: include both the application's route
packages and FlowKit's root package so Vaadin discovers the default shell, system views,
and Flow error handling.

This is Vaadin's route-discovery requirement, not custom shell composition.

## Reverse-Proxy Public Path Prefix Rewriting

When a reverse proxy or gateway strips a public path prefix before forwarding to the
Spring Boot application, use FlowKit's shared `runtime` `public-path-prefix` capability
under the `flowkit.*` namespace rather than writing ad-hoc servlet redirect or cookie
rewriting filters:

- Supports either a static configured prefix or a trusted forwarded-prefix header.
- Rewrites same-host and root-relative redirect `Location` headers, root-scoped
  `Set-Cookie` paths, and startup servlet session cookie paths.
- Remains completely inert when no prefix or forwarded header is configured.
- Works identically for standalone `runtime` frontends and `admin` consoles, and runs
  ahead of fenced Redis session failover so failover cookies receive the public prefix.

Route exact `flowkit.*` property keys and defaults to the selected FlowKit release's
configuration guide.

## Standalone Or Embedded `@Route` Views And Spring Boot AOT (`@FlowRoutePrototype`)

When a standalone or coexisting embedded business route uses `@Route(autoLayout = false)`
(see `shell-boundaries.md`):

- **Annotate constructor-injected `@Route` views with `@FlowRoutePrototype`** (or register
  them explicitly as Spring `prototype`-scoped beans). FlowKit's Spring Boot AOT processor
  generates direct constructor wiring and reflection hints and fails fast on
  singleton-scoped `@Route` or `@Layout` beans, preventing shared-component state
  corruption and runtime reflective autowiring failures under AOT.
- **Session and route isolation**: Keep standalone/embedded routes isolated from the admin
  shell's HTTP session, authentication state, and cookie scope. Read `session-failover.md`
  for `SessionScopeMatcher` (`COEXIST` / `FRONTEND_ONLY` / `ADMIN_ONLY` / `ALL`),
  `FlowBeanResolver`, and stateful view serialization safety.
- **Package discovery and production anchor**: Include the route's package in
  `@EnableVaadin` when explicit scan roots are declared, and follow
  `production-anchor.md` so all dynamically constructed components enter the production
  bundle.

## Database

Follow `references/identity.md` for identity ownership when `admin` is selected. When
FlowKit owns its schema, use the selected release's database and migration setup, and
keep host migrations separate. When the host supplies identity, or when only `runtime`
(with or without `failover-redis`) is selected, FlowKit needs no database.

## Configuration

Use the selected release's `flowkit.*` namespace. Do not invent a second configuration
namespace.

Route exact property keys, default values, and environment-variable mappings to the
selected FlowKit release documentation.
