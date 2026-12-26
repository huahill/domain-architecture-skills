# Shell Boundaries

## Default Shell Ownership

VAdmin owns the default administration shell: the responsive layout, navigation,
brand area, locale and color-scheme controls, user menu, and the system administration
pages (Users, Roles, Permissions, Audit). A normal consumer does not define a layout,
theme, `AppShellConfigurator`, or system pages.

## What Consumers Must Not Do

- Do not copy or recreate the default shell, layout, theme, or system pages.
- Do not partially replace selected shell components, individual system pages, or
  theme internals.
- Do not register a global stylesheet, mutate global theme properties, or target
  Vaadin component internals from a business module.
- Do not depend on shell or theme selectors or tokens from a business module.

## Business Module Presentation

Do not add business-module CSS. A business administration view uses the shared patterns in
`page-interactions.md` and Aura-native Vaadin component variants, such as button
priority. VAdmin ships Vaadin's Aura theme for the shell and system pages. There is no
consumer appearance setting, and a business module does not retarget component internals.

### Aura-Only / Zero-Lumo Rule

VAdmin runs on Vaadin's Aura theme. Do not use Lumo CSS tokens, utility classes, or
component variants anywhere in administration views or coexisting Flow routes:

- Never reference `--lumo-*` CSS custom properties.
- Never use `LumoUtility` classes.
- Never apply `ButtonVariant.LUMO_*`, `RadioGroupVariant.LUMO_*`, or other `LUMO_*`
  component variants.

Under Aura, Lumo tokens and variants silently fail to apply or behave inconsistently.
Use Aura-native component variants everywhere, and use `--vaadin-*` theme tokens only
where custom styling is explicitly permitted (a full shell replacement or an isolated
standalone/embedded route).

## Coexisting Standalone Or Embedded Business Routes

Keep administration module views strictly separate from standalone or embedded business
frontends that share the same process:

| Mode | Route & shell | Styling | Runtime & session |
|---|---|---|---|
| **Administration module view** | Declared in `AdminModule`; **no `@Route`**; rendered inside VAdmin's shell | **No business-module CSS**; shared patterns and Aura-native variants only | VAdmin shell session and permission catalog; anchored via `AdminModuleViewAnchor` |
| **Standalone or embedded business route** | Opts out of the admin shell with **`@Route(autoLayout = false)`**; never partially replaces the admin shell | Styles strictly scoped to the route's own root container so they never leak into or mutate the admin shell or global Aura tokens; still zero-Lumo (`--vaadin-*` tokens and Aura-native variants only) | Isolated from the admin shell's session, authentication state, and cookie scope; explicit Spring `prototype` bean when constructor-injected under Spring Boot AOT; still anchored for production bundles |

See `spring-boot-runtime.md` for Spring Boot AOT `prototype` bean registration and
session safety, and `production-anchor.md` for production bundle anchoring.

## Full Shell Replacement

A custom shell is an explicit, complete replacement — not a customization mechanism
for isolated header, navigation, page, or styling fragments. Only choose it when
the complete product boundary requires a different shell.

A replacement means the consumer owns:

- An alternative `AppShellConfigurator` and `@Theme` configuration.
- A complete layout (`AdminHostLayout`).
- Production frontend anchors for every dynamic view it composes.

The replacement still uses VAdmin's module assembly, permission catalog, route
registration, and composite translations. Most consumers should keep the default
shell unchanged.
