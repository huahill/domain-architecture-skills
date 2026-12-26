# Fenced Redis Session Failover And Stateful View Safety

Read this reference when deploying multiple replicas with Vaadin Flow, when admin and
standalone/embedded frontend routes coexist on the same host/domain, or when auditing
stateful Flow views for session serialization and sensitive-state safety.

Route exact Maven coordinates, `flowkit.*` property keys, TTL defaults, and Redis client
configuration (`spring.data.redis.*`) to the selected FlowKit release documentation.

## When To Opt Into Fenced Redis Session Failover

- Keep Redis out of single-replica `runtime` or `admin` deployments.
- Opt into FlowKit's fenced Redis failover capability only for multi-replica deployments
  where Vaadin Flow sessions must fail over across replicas without concurrent mutation
  races.
- FlowKit guards each active session request with an atomic Redis lease, renews leases in
  the background for slow requests, checks an envelope schema version before Java
  deserialization during rolling upgrades (degrading cleanly instead of crashing on
  incompatible envelopes), bypasses the lock for static Vaadin/Aura assets and actuator
  endpoints, and fails closed with HTTP `503` if the lease times out or Redis is
  unavailable.

## `SessionScopeMatcher` Modes And Same-Origin Cookie Isolation

Select the built-in scope mode under `flowkit.*` or supply a custom `SessionScopeMatcher`
bean when path rules are application-specific:

| Mode | Scope behavior | Cookie isolation |
|---|---|---|
| `ALL` | All non-bypassed Flow traffic shares one failover scope | Dedicated failover cookie, distinct from container `JSESSIONID` |
| `FRONTEND_ONLY` | Only frontend routes use fenced Redis failover; admin/native sessions pass through | Dedicated frontend failover cookie; leaves admin/native sessions untouched |
| `ADMIN_ONLY` | Only admin routes use fenced Redis failover; frontend/native sessions pass through | Dedicated admin failover cookie; leaves frontend/native sessions untouched |
| `COEXIST` | Both admin and frontend use fenced Redis failover in the same container and browser origin | **Independent cookie names, session ID prefixes, and Redis key namespaces** for admin vs. frontend |

Never let coexisting admin and frontend entry points on the same origin share one
`JSESSIONID`. In `COEXIST` mode, distinct cookies and Redis namespaces prevent browser
tabs or embedded iframes from colliding or overwriting each other's authentication and
UI state.

### Shared Servlet Root, `v-r=init&location`, And Gateway `Referer` Stripping

When admin and frontend share a servlet root or run behind a reverse proxy:

- **Bootstrap classification (`v-r=init&location`)**: Vaadin bootstrap requests on a
  shared servlet root carry the logical route in `v-r=init&location=...`. FlowKit joins
  the servlet path and `location` before matching scope patterns so frontend routes under
  a shared root classify into the frontend scope rather than a catch-all admin pattern.
- **Callback disambiguation and gateway `Referer` stripping**: Vaadin UIDL, heartbeat,
  and push callbacks (`v-r=uidl`, `heartbeat`, `push`) disambiguate scopes using the
  `Referer` header after stripping the configured reverse-proxy `public-path-prefix`
  (static prefix or trusted forwarded header), then fall back to scope cookies and the
  configured `no-referrer` callback policy for embedded iframes that omit `Referer`.
- **Filter order**: Keep reverse-proxy `public-path-prefix` rewriting ahead of the
  failover filter (so failover `Set-Cookie` paths receive the public prefix) and keep the
  failover filter ahead of Spring Security.

## Stateful Flow View Session Serialization, `FlowBeanResolver`, And Sensitive State

Vaadin Flow holds stateful views inside the HTTP session. Whenever sessions may be
serialized, persisted in Redis, or failed over across replicas, enforce these safety
rules on every stateful administration view and coexisting `@Route` view:

- **Mark service dependencies and cached read snapshots `transient`**: Injected
  application services, gateways, repositories, and cached read snapshots or view models
  stored on a view or dialog helper must be `transient` so non-serializable Spring proxies
  and stale data graphs are never written into Redis session storage.
- **Re-resolve Spring beans via `FlowBeanResolver`**: After session deserialization or
  replica failover, `transient` service references start as `null`. Resolve required
  Spring beans on demand through FlowKit's `FlowBeanResolver` instead of serializing
  Spring proxies or capturing non-serializable beans inside UI listener lambdas.
- **Reload `transient` snapshots on demand after deserialization**: Secondary dialogs,
  drawers, row actions, and command handlers must guard against `null` `transient`
  snapshots after deserialization and reload required facts from the application layer on
  demand instead of assuming earlier in-memory state survived.
- **Never write plaintext credentials or secrets into Vaadin component `StateNode`**: Do
  not store passwords, raw bearer or access tokens, API keys, or session secrets in
  component values, element properties, component attributes, or any state attached to
  Vaadin's `StateNode` tree. Component state is serialized into external session stores
  and exposed outside process memory. Keep secrets out of the component tree and resolve
  short-lived or revocable server-side credentials only at the service boundary.

## Built-In Admin System View Serializability Verification

FlowKit's default shell and built-in administration views (Users, Roles, Permissions,
Audit, External Grants, and default home) are built to round-trip through Java
serialization and re-resolve services via `FlowBeanResolver` after failover.

For every consumer business view that participates in session failover (administration
module view or standalone `@Route`), add a focused serialization round-trip test that:

1. serializes and deserializes the live view instance (`ObjectOutputStream` /
   `ObjectInputStream`);
2. binds a fresh Spring test context via `FlowBeanResolver` and exercises locale change,
   refresh, secondary dialog, or command paths;
3. proves no non-serializable service proxy was captured and no `null` `transient`
   snapshot crashes post-failover interaction.
