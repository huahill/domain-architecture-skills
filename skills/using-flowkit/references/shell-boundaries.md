# Shell Boundaries

## Default Shell Ownership

When the `admin` capability is selected, FlowKit owns the default administration shell:
the responsive layout, navigation, brand area, locale and color-scheme controls, user menu,
and the built-in system administration pages (Users, Roles, Permissions, Audit, External
Grants). A normal consumer does not define a layout, theme, `AppShellConfigurator`, or
system pages.

## What Consumers Must Not Do

- Do not copy or recreate the default shell, layout, theme, or system pages.
- Do not partially replace selected shell components, individual system pages, or
  theme internals.
- Do not register a global stylesheet, mutate global theme properties, or target
  Vaadin component internals from a business administration module.
- Do not depend on shell or theme selectors or tokens from a business administration module.

## Business Module Presentation

Do not add business-module CSS. A business administration view uses the shared patterns in
`page-interactions.md` and Aura-native Vaadin component variants, such as button priority.
FlowKit ships Vaadin's Aura theme for the shell and system pages. There is no consumer
appearance setting, and a business module does not retarget component internals.

### Aura-Only / Zero-Lumo Rule

FlowKit runs on Vaadin's Aura theme. Do not use Lumo CSS tokens, utility classes, or
component variants anywhere in administration views or standalone/coexisting Flow routes:

- Never reference `--lumo-*` CSS custom properties.
- Never use `LumoUtility` classes.
- Never apply `ButtonVariant.LUMO_*`, `RadioGroupVariant.LUMO_*`, or other `LUMO_*`
  component variants.

Under Aura, Lumo tokens and variants silently fail to apply or behave inconsistently.
Use Aura-native component variants everywhere, and use `--vaadin-*` theme tokens only
where custom styling is explicitly permitted (a full shell replacement or an isolated
standalone/embedded route).

## Administration Views Vs. Standalone Or Embedded Business Routes

Keep administration module views strictly separate from standalone or embedded business
frontends (whether deployed alone with `runtime` or sharing a process with `admin`):

| Mode | Route & shell | Styling | Runtime & session |
|---|---|---|---|
| **Administration module view** | Declared in `AdminModule`; **no `@Route`**; rendered inside FlowKit's shell | **No business-module CSS**; shared `DataWorkspace` and page patterns plus Aura-native variants only | FlowKit admin session and permission catalog; anchored via `AdminModuleViewAnchor` |
| **Standalone or embedded business route** | Opts out of the admin shell with **`@Route(autoLayout = false)`**; never partially replaces the admin shell | Styles strictly scoped to the route's own root container so they never leak into or mutate the admin shell or global Aura tokens; still zero-Lumo (`--vaadin-*` tokens and Aura-native variants only) | Isolated from the admin shell's session, authentication state, and cookie scope (`COEXIST` when sharing an origin); `@FlowRoutePrototype` (explicit Spring `prototype` bean) when constructor-injected under Spring Boot AOT; still anchored for production bundles |

See `spring-boot-runtime.md` for Spring Boot AOT `@FlowRoutePrototype` registration and
`public-path-prefix` rewriting, `session-failover.md` for cookie/session isolation and
serialization safety, and `production-anchor.md` for production bundle anchoring.

## Full Shell Replacement

A custom shell is an explicit, complete replacement — not a customization mechanism
for isolated header, navigation, page, or styling fragments. Only choose it when
the complete product boundary requires a different shell.

A replacement means the consumer owns:

- An alternative `AppShellConfigurator` and `@Theme` configuration.
- A complete layout (`AdminHostLayout`).
- Production frontend anchors for every dynamic view it composes.

The replacement still uses FlowKit's module assembly, permission catalog, route
registration, and composite translations. Most consumers should keep the default
shell unchanged.
