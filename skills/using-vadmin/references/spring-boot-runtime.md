# Spring Boot Runtime Adapter

Spring Boot is currently the only supported runtime for VAdmin. This reference covers
the adapter-specific setup. For exact Maven coordinates, property keys, and
auto-configuration behavior, use the selected VAdmin release documentation as the
source of truth.

## Dependency ownership and compatibility

The application owns Spring Boot and its dependency management. Keep the host's
parent or dependency management in charge of Spring Framework and Spring Security.
Use the selected release's getting-started guide to import VAdmin dependency
management and add the starter. Let VAdmin align Vaadin. Avoid copying the Boot
version from VAdmin's build or pinning individual Spring libraries to match it.

Compare the host's resolved dependencies with the compatibility matrix for that
release, when available. Treat an unlisted combination as untested. A passing
startup check covers only the features exercised. Verify startup and the host's
affected workflows, especially after dependency overrides. Route optional
development dependencies to the same guide and production builds to
`production-anchor.md`.

## Vaadin Package Discovery

VAdmin registers its default shell and system view packages for Vaadin discovery.
If the application declares `@EnableVaadin` explicitly, that declaration replaces
the default scan roots. Include the VAdmin root package so Vaadin discovers the
default shell, system views, and Flow error handling.

This is Vaadin's route-discovery requirement, not custom shell composition.

## Database

Follow `references/identity.md` for who owns identity. When VAdmin owns its
schema, use the selected release's database and migration setup, and keep host
migrations separate. When the host supplies identity, VAdmin needs no database.

## Configuration

Use the selected release's `vadmin.*` namespace. Do not invent a second configuration namespace.

Route exact property keys, default values, and environment-variable mappings to the
selected VAdmin release documentation.

## Coexisting Standalone Or Embedded `@Route` Views

When a non-admin standalone or embedded business route shares the same Spring Boot
process via `@Route(autoLayout = false)` (see `shell-boundaries.md`):

- **Explicit `prototype` bean under Spring Boot AOT**: If the `@Route` view declares
  constructor parameters for dependency injection, register it explicitly as a Spring
  `prototype`-scoped bean. Do not rely on implicit reflective instantiation, which fails
  under Spring Boot AOT.
- **Session and route isolation**: Keep the standalone/embedded route's HTTP session,
  authentication state, and cookie scope isolated from the administration shell so the
  two entry points do not cross-contaminate.
- **Package discovery and production anchor**: Include the route's package in
  `@EnableVaadin` when explicit scan roots are declared, and follow
  `production-anchor.md` so all dynamically constructed components enter the production
  bundle.

## Stateful Flow View Session Serialization And Sensitive State

Vaadin Flow holds stateful views inside the HTTP session. Whenever sessions may be
serialized, persisted externally, or failed over across replicas, enforce these
safety rules on every stateful administration view and coexisting `@Route` view:

- **Mark service dependencies and transient read snapshots `transient`**: Injected
  application services, gateways, repositories, and cached read snapshots or view models
  stored on a view or dialog helper must be `transient` so non-serializable services and
  stale data graphs are not written into session storage.
- **Reload `transient` snapshots on demand after deserialization**: After session
  deserialization or replica failover, every `transient` field starts as `null`.
  Secondary dialogs, drawers, row actions, and command handlers must check for a missing
  (`null`) snapshot and reload the required facts from the application layer on demand
  instead of assuming earlier in-memory state survived.
- **Never write plaintext credentials or secrets into Vaadin component `StateNode`**:
  Do not store passwords, raw bearer or access tokens, API keys, or session secrets in
  component values, element properties, component attributes, or any state attached to
  Vaadin's `StateNode` tree. Component state can be serialized into external session
  stores and exposed outside process memory. Keep secrets out of the component tree and
  resolve short-lived or revocable server-side credentials only at the service boundary.
