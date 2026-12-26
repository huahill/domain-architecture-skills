# Implementation Planning Handoff

Use [handoff-contract.md](handoff-contract.md) for the structured handoff identity, revision,
blocker, artifact, and planning-readiness fields. This document defines the planning gate and owner
rules that those fields represent.

## Purpose

The workflow supplies domain and architecture decisions to planning. When artifacts are persisted,
it owns their default location; a selected process companion owns its own detailed plans, tasks,
and execution state. Apply the same disciplined flow to every project, while scaling the
architecture work to the requested increment's risk.

## Default Artifact Location

For a new project that persists workflow artifacts, use:

```text
docs/domain-architecture/
  handoff.json
  handoff.md
  00-source-and-assumptions.md
  01-domain-modeling.md
  02-context-map.md
  03-architecture-guidance.md
  04-jfoundry-implementation-guidance.md
  flowkit-implementation-guidance.md
  revisions/
  adr/
  plans/
```

Create only artifacts that the request produces. `handoff.json` is required when a handoff is
persisted; it is the current coordinator artifact and uses contract `1.2`. Render `handoff.md`
from that JSON and do not edit the projection by hand. `02-context-map.md` is optional and
specialist-owned; the coordinator does not reconstruct it. The two landing files exist only when
that landing applies. Do not create `05-implementation-roadmap.md`, an agent development guide, or
another tutorial in this directory. `plans/` holds detailed plans only when no process companion
owns them.

Before replacing `handoff.json`, copy the previous active document to
`revisions/<handoff_id>.json` when its `handoff_id` differs. Do not edit a revision file. A changed
decision is replaced in its owning specialist file and recorded in the new handoff revision's
`invalidation`. Do not banner a current file as historical, and do not append a note that leaves
the old statement in force.

Existing documents outside this tree may be used as input evidence, but they do not change the
plugin output location. Do not create a second plugin artifact tree.

## Artifact Depth

Persisted workflow artifacts are this project's current decision memory. Each fact has one owner:

- `00-source-and-assumptions.md`: sources, scope constraints, and explicit non-assumptions.
- `01-domain-modeling.md`: business meaning only. Each material item has `confirmed`, `inferred`,
  or `proposed` and item-level evidence. No ports, packages, framework types, exception taxonomy,
  or dependency coordinates.
- `02-context-map.md`: context relationships and exchanged business meaning only.
- `03-architecture-guidance.md`: selected style, dependency direction, boundaries, and validation
  rules. No starter lists, coordinates, or method mechanics.
- `04-jfoundry-implementation-guidance.md`: selected capabilities, package roles, and each
  aggregate's adapter shape. It does not replace `using-jfoundry` during implementation.
- `flowkit-implementation-guidance.md`: selected application shape, runtime, identity, session
  failover mode, modules, pages, standalone routes, and permissions. It does not replace
  `using-flowkit` during FlowKit work.

Do not copy a jfoundry or FlowKit release version, BOM, or Maven coordinate into these files. Both
products continue to release. The project build file selects the version; the selected release
documentation supplies coordinates and mechanics. Resolve both again at implementation time.

## Select The Required Depth

| Increment evidence | Required workflow depth |
|---|---|
| New business landscape, system decomposition or modernization, multi-team boundary, Subdomain/Bounded Context decision, or cross-context semantic conflict | Strategic Domain Modeling first, followed only by the tactical modeling and Architecture Guidance needed for the first planning-ready context or increment. |
| New domain behavior, invariants, bounded-context ownership, or external collaboration | Domain Modeling, Architecture Guidance, then optional framework landing before detailed planning. |
| Existing architecture with a business increment | Reuse confirmed results as decisions; re-invoke the implementation specialist when coding its concern, and revisit a decision phase only when meaning or constraints change. |
| Simple CRUD under established conventions | Record why richer modeling or an architecture decision is unnecessary; then plan the change. |
| Localized fix with no business or boundary change | Diagnose and plan the fix directly; return to a specialist only when the investigation exposes changed meaning or architecture drift. |

Do not make full DDD, Hexagonal, CQRS, or framework landing mandatory for every increment. Do
not bypass the applicable decision phase merely because a detailed plan would be quicker to write.

When a task adds or moves domain/application/adapter types, adds a use case or port, or touches a
package whose responsibilities have become mixed, the detailed plan must include the Package And Type Semantics Preflight from Architecture Guidance and convert its package, type-marker, and
naming decisions into architecture tests before implementation proceeds. When a task adds or changes
expected failures, exception mapping, retry classification, or client-visible errors, the plan must also
include the Exception And Problem Contract Preflight from the JFoundry guidance and convert its
decisions into exception, ProblemMapper, runtime-mapping, and diagnostic-logging tests before
implementation proceeds. The preflight must say whether each translated technical failure reaches
the HTTP exception handler or must be logged at the outbound translation boundary.

When a task renames or moves a package, adds an adapter kind, or changes where roles are declared,
the plan re-proves the architecture rules that depend on those names and lists the counterexample
each rule must still reject.

## Verifying shared rules and architecture changes

Use the existing plan and review format. These checks require no separate report, rule numbering
or new workflow stage. Keep routine local edits proportional to their risk.

- **Plan.** Start from the approved design. For each shared rule, name the owner, each affected
  entry point and any intentional differences. Link the consuming task to a concrete test and
  expected outcome. Map structural constraints to architecture checks with a production match
  and a failing counterexample. Assign questions of business meaning to review.
- **Implement.** Look for an existing domain method, specification, transition guard or
  application decision before adding another check. Exercise the callers with the same facts.
  For a known defect, reproduce the failure first. For a behavior-preserving move, capture
  the existing behavior first.
- **Review.** At task completion, compare the implementation and test against the rule. At
  increment completion, walk the original design again, including entries missing from the plan.
  Check ownership, duplicated decisions, unnecessary abstractions and retired paths. Record
  the code location, named check and observed result, or a justified exclusion.
- **Report.** Mark a requirement unverified if required evidence is missing, even when the full
  suite passes. Report a failing check as failed. If independent review was requested but is
  unavailable, label self-review separately and leave independent review pending. Continue
  unaffected work. A planning-ready handoff says nothing about implementation completion.

## Planning-Ready Handoff

Before detailed planning, the handoff must identify:

- the smallest independently verifiable increment and explicit non-goals;
- the confirmed domain, architecture, and framework decisions the increment consumes;
- every explicitly accepted assumption the increment consumes, preserving its original item
  status and acceptance source/evidence rather than relabeling it as `confirmed`;
- the exact Subdomain scope, Bounded Context meaning and ownership, context relationships, and
  current/target decisions consumed by the increment when they are relevant;
- relevant constraints and affected boundaries;
- open questions, distinguishing blockers for this increment from nonblocking future work;
- the next planning owner: plugin-managed planning or a named process companion.

All phases consumed by the selected increment must be usable: `completed` for their declared scope
and recommended next step, or responsibly `not-applicable`. A `needs-input` result pauses only the
increments that depend on the missing fact. Deferred strategic work that the increment does not
consume remains visible but does not block planning. Do not guess an external protocol, invariant,
transaction boundary, or runtime choice to make a plan appear complete.

In a structured handoff, unresolved dependent blocker IDs are listed in
`planning_readiness.dependent_blockers`. A `ready` handoff must contain no unresolved dependent
blocker; an `interim` or `blocked` handoff can preserve all unaffected results for later revision.

Planning readiness uses the same domain evidence gate as Architecture Guidance. A consumed domain
item must be `confirmed` or an explicitly accepted assumption with acceptance source/evidence. An
`inferred` or `proposed` item without that acceptance remains uncertainty and blocks only a plan
that depends on it. Acceptance does not change the item's original status to `confirmed`.

## Planning Owners

### Plugin-Managed Planning

When no process companion is selected, the agent produces a detailed implementation plan under
`docs/domain-architecture/plans/`. The plan should state the increment goal, non-goals, affected files or modules,
model/API/persistence changes where applicable, tests, architecture checks, verification commands,
and blockers.

### Process Companion Planning

When the user selects Superpowers, OpenSpec, SpecKit, or another companion, that companion owns
its specification, detailed plan, tasks, approval gates, files, directories, commands, and
execution state. Feed the handoff into its next planning activity. The plugin continues to persist
its own results in `docs/domain-architecture/`, but does not create a
parallel detailed plan using the plugin's own format.

A companion may help gather requirements or create an initial proposal before this workflow runs.
It must consume the resulting handoff before finalizing a detailed plan or dependent tasks.

### Later Companion Adoption

An existing project can adopt a companion after an independent domain/architecture pass. The
companion reads the persisted specialist results and handoff, preserves confirmed decisions and
open questions, and creates only its own planning artifacts. Do not repeat completed decision
phases merely because a companion was added. Re-run a decision phase when the evidence is stale, a
business meaning changed, or a proposed implementation conflicts with an existing constraint.
When the companion later implements a specialist concern, execute that specialist against the
persisted decisions rather than coding from the handoff documents alone.

## Return Path

Implementation discoveries that alter Subdomain scope, Bounded Context meaning, team or rule
ownership, a context relationship, current/target intent, or other business meaning return to
Domain Modeling. Discoveries that alter architecture boundaries or dependency direction without
changing those domain decisions return to Architecture Guidance. Framework conflicts return to
JFoundry Implementation Guidance when applicable. Coding Java in a confirmed jfoundry project is not
by itself a return-path event, whether the change is domain or application code or a previously
decided persistence, messaging, or runtime adapter: execute `using-jfoundry`
against the existing decisions, and write back only newly confirmed project-specific choices.
Preserve unaffected completed results. The planning owner updates its own artifacts after the
revised handoff is available.

## Workflow engine replacement

Route lifecycle and recovery meaning to modeling, replacement boundaries and counterexamples to
architecture guidance, and supported runtime capabilities to the applicable implementation skill.
For a persistent engine, identify one active writer at cutover, prove the target can read the
required histories and waiting identities, and rehearse how incomplete evidence is handled.
Record the point after which restoring an old snapshot would lose new effects. Verify the business
contracts and retire the replaced writers and schedules together. Keep evidence for each decision.
