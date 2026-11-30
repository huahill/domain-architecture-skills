# Spring Boot Runtime Adapter

Spring Boot is currently the only supported runtime for VAdmin. This reference covers
the adapter-specific setup. For exact Maven coordinates, property keys, and
auto-configuration behavior, use the selected VAdmin release documentation as the
source of truth.

## Dependency

Import `vadmin-bom`, then add `vadmin-spring-boot-starter` without its own
version. `${vadmin.version}` is the only VAdmin version the consumer writes.
Do not define `vaadin.version` or import `vaadin-bom`.

The starter aggregates the default shell, system administration, module assembly,
and all Spring adapters in one dependency.

VAdmin does not manage Spring Boot. The application keeps its own Spring Boot
parent or dependency management. Do not copy a Spring Boot version from VAdmin.

For `spring-boot:run` development, also add Vaadin's optional development server
directly. It is intentionally not transitive and is excluded from the production
artifact.

The production frontend plugin cannot be managed by the BOM. Follow
`production-anchor.md` for its version.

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
