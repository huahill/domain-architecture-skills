# Production Frontend Anchor

## Production Frontend Plugin

Follow the selected FlowKit release's deployment guide to inspect the application's
dependency tree. Match the production frontend plugin to the resolved Flow server version
managed by FlowKit. A Maven BOM cannot set a plugin version. The Vaadin platform
and Flow server can have different patch versions.

## Why An Anchor Is Needed

FlowKit registers consumer administration view routes dynamically from `AdminModule`
metadata at startup. Vaadin's production frontend bundle needs a static reference to each
view class to include it in the optimized bundle. Without the anchor, the view renders in
development mode but is missing from the production artifact.

## How To Add The Anchor

Flow follows `@Uses` only from an entry point such as a `VaadinServiceInitListener`.
A Spring Boot application class is not an entry point, so `@Uses` on that class does
not put the view or its components, such as `TextArea`, into the production bundle.

Subclass `io.github.huahill.flowkit.flow.navigation.AdminModuleViewAnchor` and put one
`@Uses` on the subclass for each consumer dynamic view:

```java
@Uses(InventoryView.class)
@Uses(OrderDetailView.class)
public final class InventoryFrontendAnchor extends AdminModuleViewAnchor {
}
```

Place the subclass with the module's inbound adapter. One subclass can anchor every
dynamic view. Flow discovers it by subtype scan.

## Standalone Or Embedded `@Route` Views

Standalone or coexisting non-admin business routes that opt out of the shell with
`@Route(autoLayout = false)` still depend on Vaadin's production frontend bundle scan.
Ensure every such route class and any dynamically or conditionally constructed views,
dialogs, or components it renders remain statically reachable through a Flow-scanned
entry point (for example, via `@Uses` on an `AdminModuleViewAnchor` subclass when `admin`
is present, or via `@Uses` on the `@Route` view or another Flow entry point in a
`runtime`-only application). Never place `@Uses` on the Spring Boot application class.

## Rules

- Add `@Uses` for consumer views declared in a business `AdminModule` (and for any
  dynamically instantiated components used by coexisting `@Route(autoLayout = false)`
  views that are not statically reachable by Flow) on the `AdminModuleViewAnchor`
  subclass or another Flow-scanned entry point.
- Do not put `@Uses` on the Spring Boot application class or any other class that Flow does not visit.
- Do not register the subclass as a Spring bean or through `META-INF/services`. The inherited `serviceInit` is empty and final.
- Do not add `@Uses` for FlowKit's built-in system views (Users, Roles, Permissions,
  Audit, External Grants). FlowKit owns those anchors.
- Do not put `@Route` on a business administration view declared in `AdminModule`.
  Admin route registration is driven by module metadata, not by `@Route`. Only
  standalone or coexisting embedded non-admin routes use `@Route(autoLayout = false)`.
