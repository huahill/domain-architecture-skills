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
