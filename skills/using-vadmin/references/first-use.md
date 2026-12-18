# First Use Guide

## Minimal Prompt

Use this prompt when adding VAdmin to a Java application:

```text
Use $using-vadmin to add VAdmin administration to a Java application.
Base package: PACKAGE_NAME
Runtime: Spring Boot, undecided
Identity: VAdmin-owned, host-supplied, or undecided
```

## Agent Sequence

The agent should:

1. Confirm the base package and check the application's Java version against the selected VAdmin release.
2. Resolve the runtime. Spring Boot is currently the only supported runtime. For an undecided runtime, proceed with framework-neutral module declaration and record the pending adapter choice.
3. For Spring Boot, use `spring-boot-runtime.md` to check compatibility and package discovery. Follow the selected release's getting-started guide for dependencies and `production-anchor.md` for the production frontend plugin.
4. Resolve identity ownership. Read `identity.md`. VAdmin-owned IAM uses the selected release's database and sign-in setup. When identity is host-supplied, implement VAdmin identity contracts as outbound adapters and wire them from the composition root.
5. Declare each business `AdminModule` bean. Read `module-declaration.md` for the required metadata.
6. Implement each business view from `page-interactions.md`.
7. Subclass `AdminModuleViewAnchor` and add one `@Uses` for each dynamic view. Read `production-anchor.md`. Do not put those annotations on the Spring Boot application class.
8. Run Maven verification.

## Architecture-Neutral Defaults

Use these defaults when the user asks for scaffolding and the choice is independent of architecture:

- A Java version supported by the selected VAdmin release
- Spring Boot runtime (the only currently supported runtime)
- VAdmin-owned IAM, using the selected release's default sign-in and database
- No additional external sign-in unless explicitly requested
- Aura appearance as shipped by VAdmin, with no business-module CSS

## When To Ask Before Proceeding

Ask before continuing when:

- The base package is unknown.
- The identity owner is unknown and database setup depends on it.
- The user requests external sign-in but does not identify the provider configuration.
- A full shell replacement is implied but the user has not confirmed it.
