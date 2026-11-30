# VAdmin Implementation Guidance Result

Return this result envelope after completing the decision flow. Use `completed` when
the adoption setup is actionable; use `needs-input` only when a missing choice blocks
responsible implementation.

## Result Format

```text
VAdmin Implementation Guidance Result
  status: completed | needs-input
  runtime: Spring Boot | undecided
  identity: vadmin-owned | host-supplied | undecided
  modules:
    - module-id
      pages: [page-id, ...]
      permissions: [permission-code, ...]
      translation-bundles: [base-name, locales]
      production-anchors: [view-class, ...]
  assumptions:
    - ...
  unresolved:
    - ...
  next-activity: ...
```

## Status Semantics

- `completed`: the consumer can proceed to add dependencies, declare modules, and
  run verification.
- `needs-input`: a blocking choice is unresolved (for example, the identity owner
  is unknown and database setup depends on it). Preserve completed results, emit an
  interim result, and ask the smallest blocking question.

## Migration

Results from 0.6.1 recorded a consumer appearance choice. Omit that field. VAdmin
ships Aura, and a business view follows `page-interactions.md` instead of selecting
an appearance.

Results that used `local-iam` or `oidc` mean VAdmin-owned identity. `self-provided`
means host-supplied identity. Record `vadmin-owned` or `host-supplied`. Do not add a
sign-in mode or database product to this result.

## What To Record

Do not record a VAdmin release version, BOM, or Maven coordinate. VAdmin keeps releasing. The project build selects the current release, and implementation resolves coordinates from that release and its documentation.

- The confirmed runtime and identity owner. Do not record a sign-in mode or database product.
- Each declared module with its pages, permissions, and translation bundles.
- Whether every dynamic view has `@Uses` on a subclass of `AdminModuleViewAnchor`. `@Uses` on the Spring Boot application class does not count.
- Whether the default shell is retained or a full replacement is intended.
- Whether each business view follows `page-interactions.md`, including busy, no data, filtered-empty, failure, and confirmation where those conditions apply.
- Assumptions made when the user did not specify a choice.
- Unresolved choices that do not block the current step but should be tracked.
