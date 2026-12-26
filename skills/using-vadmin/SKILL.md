---
name: using-vadmin
description: Guide AI agents and developers when adding or modifying VAdmin administration capabilities in a Java application. Use for runtime adapter selection, dependency setup, AdminModule declaration, permission and translation resources, production frontend anchors, identity and access configuration, shell boundary decisions, and administration page interaction. Re-invoke when adding modules, adding or changing a business administration view, changing identity strategy, or modifying the default shell. Do not use for maintaining VAdmin internals.
---

# Using VAdmin

Use this skill for downstream applications that adopt VAdmin, not for changing VAdmin itself. It turns an already selected architecture into VAdmin capability decisions, runtime adapter setup, module declarations, and verification.

## Decision Flow

1. Identify the VAdmin release selected by the application build. Check its getting-started guide for Java requirements and tested runtime combinations.
2. Confirm the runtime. VAdmin currently supports Spring Boot as the only runtime; other runtimes (Helidon, Quarkus) are future adapters. Record an undecided runtime as a pending choice and do not block framework-neutral module declaration.
3. For Spring Boot, read `references/spring-boot-runtime.md`. Keep the application's Spring dependency management, check the resolved versions and package discovery, and follow `references/production-anchor.md` for the production frontend plugin.
4. Confirm who owns identity. Read `references/identity.md`. VAdmin-owned IAM keeps VAdmin's accounts, grants, and system pages; resolve its database and sign-in from the selected release. Host-supplied identity implementations belong in outbound adapters; the composition root only wires them.
5. Read `references/module-declaration.md` and declare each business `AdminModule` bean with module ID, pages, permissions, icon keys, and bilingual translation bundles. Read `references/production-anchor.md` and subclass `AdminModuleViewAnchor`, adding one `@Uses` on that subclass for each dynamic view.
6. When adding or changing a business administration view, read `references/page-interactions.md` and compose that view from the shared pattern for its workflow.
7. Run the narrowest relevant Maven verification and return the VAdmin Implementation Guidance Result.

## Non-Negotiable Boundaries

- Do not copy or recreate the default shell, theme, system administration pages, or `AppShellConfigurator`. VAdmin owns them.
- Do not put `@Route` on a business administration view. VAdmin registers admin routes from `AdminModule` page metadata. Coexisting standalone or embedded business routes opt out of the admin shell with `@Route(autoLayout = false)` and stay isolated from its styles and session; see `references/shell-boundaries.md`.
- Do not bypass the service-level permission check. Navigation visibility and route guards improve the experience; the authoritative boundary is in the application or platform use case.
- Do not add business-module CSS, register a stylesheet, mutate theme properties, or target Vaadin component internals from an administration module. Under Vaadin's Aura theme, never use Lumo tokens, utilities, or variants (`--lumo-*`, `LumoUtility`, `ButtonVariant.LUMO_*`, `RadioGroupVariant.LUMO_*`); use shared page patterns, Aura-native component variants, and `--vaadin-*` tokens where custom styling is permitted.
- Keep stateful Flow views session-safe: mark injected services and cached read snapshots `transient`, reload missing snapshots on demand after deserialization, and never store plaintext credentials or tokens in Vaadin component `StateNode` state.
- Do not add `@Uses` for VAdmin's built-in system views. VAdmin owns those production anchors.
- Do not put `@Uses` on the Spring Boot application class. Flow does not visit that class while building the production bundle. Subclass `AdminModuleViewAnchor` instead.
- Do not partially replace the shell. A custom shell is an explicit complete replacement.
- Do not implement VAdmin identity or audit contracts in the composition root. Those are secondary adapters.
- Do not model host IAM tables as the host's aggregate repositories.

## Reference Routing

| Need | Read |
|---|---|
| First-use prompt, agent sequence, and when to ask | `references/first-use.md` |
| AdminModule declaration: ID, pages, permissions, translations | `references/module-declaration.md` |
| `@Uses` production frontend anchors | `references/production-anchor.md` |
| Identity ownership: VAdmin-owned IAM or host-supplied contracts | `references/identity.md` |
| Shell ownership, Aura zero-Lumo rule, full replacement, and coexisting standalone/embedded routes | `references/shell-boundaries.md` |
| Spring Boot runtime adapter setup, AOT standalone `@Route` beans, and session isolation | `references/spring-boot-runtime.md` |
| Stateful Flow view session serialization and sensitive-state safety | `references/spring-boot-runtime.md` |
| Business administration view interaction | `references/page-interactions.md` |
| Result format, assumptions, and unresolved choices | `references/implementation-guidance-result.md` |

Use the selected VAdmin release documentation as the source of truth for Maven coordinates, configuration properties, API signatures, and framework behavior. This skill deliberately does not maintain a dependency catalog or property reference for those versioned facts.
