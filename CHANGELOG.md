# Changelog

This file records notable changes to the Domain Architecture plugin. It follows
[Keep a Changelog 2.0.0](https://keepachangelog.com/en/2.0.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

The history below follows Git tags. Changes to the plugin manifests can
precede a tag. See [earlier tags](https://github.com/huahill/domain-architecture-skills/tags)
for previous versions.

## [Unreleased]

### Changed

- **Breaking:** Select `using-flowkit` in place of `using-vadmin`. New
  handoffs use contract 1.2 and `flowkit-implementation-guidance`. Existing
  1.0 and 1.1 handoffs remain readable.
- Workflow and persistence guidance now calls out N+1 SQL writes in loops
  and recommends batching related writes.

### Added

- FlowKit guidance covers standalone and administration routes, Aura styling,
  session serialization, and safe failover.
- Command guidance distinguishes local idempotent replay from remote operations
  whose outcome must be reconciled before retrying.
- Architecture guidance covers presentation decisions and reuse of domain
  values in inbound contracts.

## [0.13.2] - 2026-12-21

### Fixed

- Clarified which layer owns port vocabulary and which roles architecture
  checks need to cover.

[Unreleased]: https://github.com/huahill/domain-architecture-skills/compare/v0.13.2...main
[0.13.2]: https://github.com/huahill/domain-architecture-skills/compare/v0.13.1...v0.13.2
