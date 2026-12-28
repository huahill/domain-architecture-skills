# Upstream JFoundry Documentation Lookup

This skill owns project decisions. JFoundry's selected release owns Maven coordinates, APIs, configuration, supported runtime composition, and implementation details. Before writing any of those facts, consult the documentation and source that match the project's resolved JFoundry version.

## Resolve The Version First

Read `references/version-selection.md`. For an existing project, inspect its effective Maven model instead of assuming that the newest jfoundry documentation applies. Prefer the matching release tag, published artifact documentation, or source checkout over the `main` branch when they differ.

## Lookup Map

| Project concern | Upstream documentation to consult |
|---|---|
| Maven BOM and artifacts | Release dependency-management POMs and the matching runtime assembly guide |
| Application Java language baseline | Selected release compatibility documentation |
| Workflow engine contracts and supported combinations | Selected release workflow guide (`capabilities/workflow.md` when available), matching runtime documentation and tests |
| Lifecycle transitions, specifications and ordered rejection rules | Selected release modeling guide (`modeling/state-machine.md` when available) and matching domain source |
| Aggregate repository contract and persistence boundary | Aggregate-persistence and selected persistence implementation guides |
| Reliable publication and consumption | Reliable-messaging guide and selected store/transport implementation guide |
| Command idempotency and failure replay (Mode A/B, reconcilers, SQL templates, and Problem Details mappings) | Selected release idempotency guide (`capabilities/idempotency.md` when available), matching runtime documentation and tests |
| Framework schema verification, unified table prefix, online DDL baseline, DBA plan export, and optional framework migrator | Selected release schema-management guide (`persistence/schema-management.md` when available) and matching runtime documentation |
| Bounded framework observability, workflow trace propagation, and JDBC datasource observation | Selected release observability guide (`capabilities/observability.md` when available) and matching runtime documentation |
| Spring, Quarkus, or Helidon assembly | Matching runtime implementation and configuration guide |
| Properties, auto-configuration, APIs, and Native Image behavior | Matching release documentation and source |
| Spring Boot AOT + GraalVM Native Image optional capability | Matching Spring implementation guide, compatibility evidence, and the selected profile's consumer test for the persistence, lock, or scheduler combination |
| Architectural units, calling-side policy, and separate role/boundary verification | Selected release architecture-rule guide: unit declarations, verification composition, exclusions, and project-side guards |
| Native jMolecules architecture annotations and jfoundry ArchUnit rules | Selected release architecture-styles and architecture-rule guides, including their jMolecules sources |

When the exact version's documentation is unavailable, inspect the tagged source POMs and source code for that release. If neither is available, state the version mismatch and treat configuration-sensitive behavior as an open question rather than copying an example from an unrelated release.
