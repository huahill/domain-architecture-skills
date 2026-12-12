# In-Process Unit Boundaries

Use this reference when several business capabilities or bounded contexts share one process and
need enforced dependency boundaries. This is a project decision, not a default architecture or a
rule that each bounded context must become exactly one package, module, service, or deployment.

## Decide The Units Before The Layers

Consume confirmed business meaning and ownership from Domain Modeling. Group by business
capability before arranging the selected style's layers, rings, or ports inside each unit. If the
proposed package cut changes model ownership or bounded-context meaning, return that question to
Domain Modeling instead of deriving it from an import graph.

Record the unit roots, responsibilities, exposed contracts, allowed callers, and code outside all
units. A unit is a dependency boundary; sharing one process does not make all internals available
to its neighbors. A separate build module is optional and requires its own justification.

## Call Direction And Contract Ownership

Decide request direction and callbacks separately. A callback is another dependency decision,
not an implicit permission for the other unit to access arbitrary internals. Record both edges
when units call each other: mutual calls create a package cycle even when each edge is allowed.

Enter through the receiving unit's explicitly exposed application boundary. Each unit owns the
models it exposes; decide which contract models a caller may reference and where translation is
needed to preserve distinct meanings. Do not introduce a shared model merely to silence a test.
A contract type's participation in a public signature does not prove that the selected verifier
will expose it automatically.

Keep the composition root outside the business units. It constructs and wires components; its
construction references are distinct from business collaboration. An exclusion needed for wiring
must have a defined scope and preserve the remaining selected architecture checks.

For Hexagonal projects, choose the calling-side path explicitly. A caller-owned outbound port and
adapter can translate the receiving unit's inbound contract when that preserves the model;
an explicitly permitted application contract reference can be appropriate for another policy.
Check that the whole path is legal under the chosen role rules and unit boundary rules. A
verifier's default or limitation does not make either path a universal DDD requirement.
For Onion projects, use the selected ring boundaries without importing Hexagonal port vocabulary.

## Verification Obligations

- Assert that every intended unit is declared and that its expected packages belong to it, so
  removing a declaration cannot produce a vacuous pass.
- Check allowed dependency directions and an explicit allowlist of cross-unit targets, including
  exposed contracts and selected contract models. Add a negative fixture for an internal target.
- Keep wiring and model exclusions narrow. Prove that excluded types retain their intended role
  checks and that a forbidden reference between the remaining units still fails.
- Reject every dependency from a business unit to the composition root, including a call to a
  static helper defined there. Move a helper that a unit's adapter needs into that adapter.
- Declare roles so that they reach the types they describe. A package annotation covers only its
  own package; see the backend guidance for Java and jMolecules.
- Choose a unit dependency policy. If mutual calls are accepted, record the allowed package cycle
  and check cycles within each unit; a global acyclicity rule would reject that chosen relation.
  Continue rejecting additional, unapproved edges rather than disabling dependency verification.
- Package and type tests prove dependency direction and exposure only. They do not prove
  stored-state ownership, transaction isolation, or absence of semantic coupling. Verify those
  concerns separately from their ownership and consistency records.

Use the existing Architecture Guidance Result fields: Decisions for the unit and cycle policy,
Dependency direction for request and callback edges, and Responsibility boundaries for contracts,
models, wiring, and stored state. This decision needs no new result section or contract version.

## Java And Kotlin Translation Sketch

Package roots can express units while type or package annotations express roles within them.
Use native jMolecules unit annotations when that implementation is selected, and verify both
referring-role permissions and target exposure. Obtain exact declarations and rule behavior from
the selected integration version rather than treating an annotation name as the whole contract.
Java package metadata and Kotlin metadata types are ecosystem translation choices, not additional
business boundaries. For confirmed jfoundry use, route landing mechanics to `using-jfoundry`.
Other languages can express the same chosen boundaries with their own packages, modules,
namespaces, exported interfaces, and dependency tests.

## Sources And Limits

- [jMolecules cross-architectural-unit verification](https://github.com/xmolecules/jmolecules-integrations/issues/418)
  is a practical Java/Kotlin reference for distinguishing dependencies within a unit from calls
  between units. The issue starts from an adapter-to-port conflict; selected implementation
  documentation and source determine the actual verification semantics.
- [Spring Modulith application modules](https://docs.spring.io/spring-modulith/reference/fundamentals.html#modules)
  provide a comparison model with a provided interface, internal components, a required interface,
  and explicitly exposed named interfaces. Use its Spring-specific mechanics only when selected;
  do not assume its module detection or dependency policy equals jMolecules architectural units.
- DDD supplies bounded-context meaning and model ownership. These enforcement mechanisms are
  implementation guidance; neither defines a mandatory DDD package tree or deployment topology.
