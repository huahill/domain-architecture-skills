# FlowKit Implementation Guidance Result

Return this result envelope after completing the decision flow. Use `completed` when
the adoption setup is actionable; use `needs-input` only when a missing choice blocks
responsible implementation.

## Result Format

```text
FlowKit Implementation Guidance Result
  status: completed | needs-input
  shape: runtime | admin | runtime+failover-redis | coexist | undecided
  runtime: Spring Boot | undecided
  identity: flowkit-owned | host-supplied | not-applicable | undecided
  session-failover: disabled | ALL | FRONTEND_ONLY | ADMIN_ONLY | COEXIST | custom | undecided
  modules:
    - module-id
      pages: [page-id, ...]
      permissions: [permission-code, ...]
      translation-bundles: [base-name, locales]
      production-anchors: [view-class, ...]
  standalone-routes: [route-class, ...]
  assumptions:
    - ...
  unresolved:
    - ...
  next-activity: ...
```

## Status Semantics

- `completed`: the consumer can proceed to add dependencies, declare modules or standalone routes,
  configure runtime/failover boundaries, and run verification.
- `needs-input`: a blocking choice is unresolved (for example, the application shape or identity
  owner is unknown and dependency or database setup depends on it). Preserve completed results,
  emit an interim result, and ask the smallest blocking question.

## Migration

FlowKit supersedes the earlier VAdmin product line as a single-repository modular suite. Legacy
results map cleanly:

- Prior `VAdmin Implementation Guidance Result` records map to `shape: admin` (with
  `session-failover: disabled` unless multi-replica failover is selected).
- Prior `vadmin-owned`, `local-iam`, or `oidc` values map to `identity: flowkit-owned`;
  `self-provided` maps to `identity: host-supplied`. Do not add a sign-in mode or database
  product to this result.
- Omit any consumer appearance or visual-language field. FlowKit ships Aura, and business
  administration views follow `page-interactions.md` instead of selecting an appearance.

## What To Record

Do not record a FlowKit release version, BOM, or Maven coordinate. FlowKit keeps releasing. The
project build selects the current release, and implementation resolves coordinates from that
release and its documentation.

- The confirmed application shape, runtime, identity owner (or `not-applicable` for standalone
  frontend shapes), and session failover mode. Do not record a sign-in mode or database product.
- When `admin` applies: each declared module with its pages, permissions, translation bundles, and
  whether every dynamic view has `@Uses` on a subclass of `AdminModuleViewAnchor` (`@Uses` on the
  Spring Boot application class does not count).
- When standalone/embedded `@Route(autoLayout = false)` views exist: each route class, its
  `@FlowRoutePrototype` AOT registration, and its production bundle reachability.
- Whether the default shell is retained, unused (standalone frontend), or a full replacement is
  intended.
- Whether each business administration view follows `page-interactions.md`, including busy, no
  data, filtered-empty, failure, and confirmation where those conditions apply.
- When session failover applies: the `SessionScopeMatcher` mode, independent cookie/namespace
  isolation, `FlowBeanResolver` / `transient` serialization checks, and `StateNode` sensitive-state
  compliance.
- Assumptions made when the user did not specify a choice.
- Unresolved choices that do not block the current step but should be tracked.
