# Changelog

This file records notable changes to the Domain Architecture plugin. It follows
[Keep a Changelog 2.0.0](https://keepachangelog.com/en/2.0.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Versions 0.14.0 through 0.15.1 were tagged retrospectively. Their dates
are the dates of the original version commits. See [earlier tags](https://github.com/huahill/domain-architecture-skills/tags)
for previous versions.

## [Unreleased]

## [0.15.3] - 2026-12-29

### Changed

- Updated `domain-architecture-guidance` (`backend-guidance`, `hexagonal-architecture`)
  and `using-jfoundry` (`persistence-data-mappers`, `workflow`) to document high-concurrency
  guardrails: prefer atomic conditional updates or late-acquired narrow locks over holding
  hot-row `FOR UPDATE` locks across wide transactions, use insert-first idempotency with
  single-write correlation instead of redundant pre-checks and post-insert updates, avoid
  unnecessary transaction fragmentation and repeated static-catalog reloads across workflow
  steps, and warn against redundant multi-table joins, unindexed SQL `ORDER BY` over
  `TEXT`/`BLOB` tables, nested independent transactions holding multiple database connections,
  direct business queries or columns on framework workflow tables, and single-threaded
  scheduler sharing across concurrent asynchronous pollers.

## [0.15.2] - 2026-12-28

### Changed

- Updated `using-jfoundry` storage, dependency, testing, and upstream lookup
  guidance (`workflow`, `outbox-inbox`, `idempotency`, `dependencies`,
  `testing`, and `upstream-documentation`) to align framework table naming on
  unified table prefixes, document default read-only startup schema
  verification and optional framework-table migration boundaries, and route
  schema management plus bounded framework/JDBC observability (without stacking
  duplicate instrumentation wrappers) to the selected JFoundry release.

## [0.15.1] - 2026-12-28

### Fixed

- Workflow and persistence guidance now flags N+1 SQL writes in loops
  and recommends batching related writes.

## [0.15.0] - 2026-12-26

### Changed

- **Breaking:** Select `using-flowkit` in place of `using-vadmin`. New
  handoffs use contract 1.2 and `flowkit-implementation-guidance`. Existing
  1.0 and 1.1 handoffs remain readable.

### Added

- FlowKit guidance covers standalone and administration routes, Aura styling,
  session serialization, and safe failover.
- Command guidance distinguishes local idempotent replay from remote operations
  whose outcome must be reconciled before retrying.

## [0.14.0] - 2026-12-21

### Added

- Architecture guidance covers presentation decisions and reuse of domain
  values in inbound contracts.

## [0.13.2] - 2026-12-21

### Fixed

- Clarified which layer owns port vocabulary and which roles architecture
  checks need to cover.

[Unreleased]: https://github.com/huahill/domain-architecture-skills/compare/v0.15.3...main
[0.15.3]: https://github.com/huahill/domain-architecture-skills/compare/v0.15.2...v0.15.3
[0.15.2]: https://github.com/huahill/domain-architecture-skills/compare/v0.15.1...v0.15.2
[0.15.1]: https://github.com/huahill/domain-architecture-skills/compare/v0.15.0...v0.15.1
[0.15.0]: https://github.com/huahill/domain-architecture-skills/compare/v0.14.0...v0.15.0
[0.14.0]: https://github.com/huahill/domain-architecture-skills/compare/v0.13.2...v0.14.0
[0.13.2]: https://github.com/huahill/domain-architecture-skills/compare/v0.13.1...v0.13.2
