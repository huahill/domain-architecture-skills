# Identity And Access

## Ownership

Record who owns identity. The selected VAdmin release documents the sign-in
modes, database products, and schema migrations for that owner. Do not copy
them into this skill, and do not treat one sign-in mode as a rule for the
others.

### VAdmin-owned IAM

VAdmin owns accounts or external grants, roles, the permission catalog, and
the system administration pages. The host does not recreate those pages and
does not implement VAdmin's identity, authorization, audit, or administration
contracts.

When VAdmin owns the schema, use the database and migration setup in the
selected release. When the host owns that schema, the host owns the migrations
and uses the release's IAM adapter. Do not hand-write those stores, and do not
fold the tables into the host's aggregate repositories.

### Host-supplied identity

The host owns identity and authorization and disables VAdmin-owned IAM. VAdmin
then needs no database of its own. The host supplies the identity and
authorization contracts that VAdmin's framework-neutral core consumes.

Those implementations are secondary adapters, not composition-root types and not
business-aggregate persistence:

- Place JDBC, client, or other technology implementations in the host's
  outbound adapter package. In a Hexagonal host that already has a VAdmin
  adapter package, reuse it; do not invent a bounded context for platform
  identity.
- Keep configuration, conditions, and startup runners in the runtime assembly
  package. The composition root may construct the adapters; it must not own SQL.
- Do not fold a host-owned identity schema into the host's aggregate
  repositories or force it through aggregate persistence bases merely because
  the business model uses those bases. A dedicated mapper or JDBC adapter is
  the usual shape for a small host-owned identity schema.

## Permission Model

Permission codes follow `domain:resource:action`. Roles are configurable sets of
permission codes. VAdmin checks permissions in two layers:

- **Navigation and route access**: controlled by the permission declared in page
  metadata. Hides pages the user cannot access and blocks direct navigation.
- **Service-level authorization**: the authoritative boundary. Check the
  permission inside the service or command before any write operation.

The permission catalog is defined in code at startup. Administrators can grant
catalog permissions to roles through the Roles administration page, but cannot
invent new permission codes through the UI.

## Out Of Scope

Provider lifecycle, account provisioning, multi-tenancy, organization
hierarchies, and row-level data permissions stay with the identity owner. Never
bypass the service-level permission check.

Route property keys, adapter names, contract bean names, and sign-in behavior
to the selected VAdmin release documentation.
