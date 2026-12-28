# Agent Instructions

This repository contains the `domain-architecture` plugin for business-domain software architecture.

The canonical GitHub repository is `https://github.com/huahill/domain-architecture-skills`, and
the repo-owned marketplace name and installation suffix are `huahill`. Keep repository metadata,
schema identifiers, documentation links, installation commands, and Git remotes aligned with this
canonical organization.

The plugin exposes these internal skills:

- `domain-architecture-workflow`: entry-point workflow and routing.
- `domain-modeling`: framework-neutral domain modeling.
- `domain-architecture-guidance`: source-aware architecture guidance.
- `using-jfoundry`: jfoundry-specific application guidance.
- `using-flowkit`: FlowKit runtime, administration, and session failover adoption guidance.

## Scope

The repository helps agents and developers move from business requirements to domain models, architecture decisions, and optional framework-specific implementation guidance.

The plugin covers:

- Domain-Driven Design concepts and modeling workflow.
- Layered Architecture.
- Onion Architecture.
- Hexagonal Architecture / Ports and Adapters.
- CQRS, without assuming Event Sourcing.
- Architecture unit tests such as ArchUnit and ArchUnitNET.
- jMolecules-style expression for Java/Kotlin.
- jfoundry-specific business project guidance.
- FlowKit runtime, administration, and session failover adoption guidance.

Do not collapse DDD, Layered, Onion, Hexagonal / Ports and Adapters, CQRS, Event Sourcing, jMolecules, jfoundry, or FlowKit into one canonical model. Attribute every recommendation to the right level: domain modeling, architecture style, implementation guidance, framework convention, or project-local decision.

## Skill Boundaries

- Treat the plugin as the installation and distribution unit. The `skills/` directories are plugin-internal capabilities and compatibility assets, not independent products.
- Keep `.agents/plugins/marketplace.json` as the repo-owned `huahill` marketplace entry for Codex and other compatible agents. It should point at the repository root plugin with `source.source: "local"` and `source.path: "./"`.
- Keep `.claude-plugin/marketplace.json` as the repo-owned marketplace entry for Claude Code. Do not force Claude Code to consume the Codex marketplace schema.
- Keep `domain-architecture-workflow` as a coordinator. It should route to other skills and define phase order, not duplicate their detailed references.
- Keep phase payload ownership with the specialist: `domain-modeling` returns the Domain Modeling Result, `domain-architecture-guidance` returns the Architecture Guidance Result, and `using-jfoundry` returns the JFoundry Implementation Guidance Result when jfoundry applies. The coordinator combines them into the Domain Architecture Handoff.
- Use the shared result envelope and phase statuses for substantive decisions, reviews, and implementation guidance. Do not force the full envelope onto simple conceptual explanations.
- A `needs-input` result blocks only dependent phases. Preserve completed results, emit an interim handoff, and ask one Blocking Question Round.
- Keep `domain-modeling` framework-neutral. It should not assume jfoundry, Spring, .NET, Go, Python, or a specific architecture style.
- Keep Subdomains and Bounded Contexts distinct. A Subdomain describes the problem space; a Bounded Context defines where a model and Ubiquitous Language apply. Neither implies a one-to-one mapping to a business capability, team, module, system, database, microservice, or deployment boundary.
- Invoke strategic modeling only when the requested decision needs it. Do not require enterprise-wide landscape work for an independent increment whose relevant context meaning, rules, and relationships are already usable.
- Keep problem-space modeling separate from architecture and deployment mapping. Domain Modeling may describe exchanged business meaning and model-protection needs, but Architecture Guidance owns interface placement, integration mechanisms, dependency direction, and deployment consequences.
- For material modeling items, preserve item-level `confirmed | inferred | proposed` status and evidence. Distinguish observed current meaning from proposed target meaning, especially when technical artifacts are the evidence.
- Treat `completed` as complete only for the declared modeling scope, depth, and recommended next activity. Deferred work blocks only decisions that depend on it and must not be presented as globally modeled or confirmed.
- Keep optional context-map artifacts owned by `domain-modeling`. The coordinator may preserve or reference `02-context-map.md`, but should not reconstruct the specialist payload or create a parallel context map.
- Keep `domain-architecture-guidance` source-aware. `references/source-policy.md` remains authoritative for source hierarchy.
- Keep `using-jfoundry` jfoundry-specific. Do not move general DDD methodology into it.
- Keep `using-jfoundry` a thin consumption contract for business projects. See **using-jfoundry Maintenance**.
- Skip `using-jfoundry` for non-jfoundry projects and record why no framework landing applies in the composite handoff; do not invoke the specialist merely to produce a `not-applicable` result. When jfoundry use is undecided, do not invoke the specialist or block framework-neutral Domain Modeling and Architecture Guidance. Defer the choice until a framework-specific next activity materially requires it, and record the pending optional landing in the handoff.
- Keep `using-flowkit` a thin consumption contract for downstream applications. See **using-flowkit Maintenance**.
- Skip `using-flowkit` for non-FlowKit projects and record why no framework landing applies in the composite handoff. When FlowKit adoption is undecided, do not invoke the specialist or block framework-neutral Domain Modeling and Architecture Guidance.
- Do not copy a jfoundry or FlowKit release version, BOM, or Maven coordinate into persisted `docs/domain-architecture/` artifacts. Both products keep releasing. The project build selects the version, and implementation resolves the current release.
- Do not make this repository depend on Superpowers, OpenSpec, SpecKit, or any other external process framework. They may be described only as optional companions selected by the user or already active in the project.
- Keep remote protocol translation in the business project's infrastructure adapter. Expected remote absence, conflict, and business rejection belong in the Port result; only known technical failures at an application-owned secondary Port are candidates for `ExternalAccessException` translation. Preserve the original cause, and log it at that translation boundary whenever the failure will not reach the runtime HTTP exception handler.

## using-jfoundry Maintenance

`using-jfoundry` is a consumption contract for downstream business projects. It is not a jfoundry
manual, not a second architecture skill, and not a place to freeze one project's incident into a
universal rule. Keep these instructions in this repository-root `AGENTS.md`; do not add a per-skill
`AGENTS.md`.

### Three Layers

Classify every finding before editing. Put it in one layer only.

| Layer | Owner | Ask | Typical content |
|---|---|---|---|
| Modeling and architecture | `domain-modeling`, `domain-architecture-guidance` | What is the model, and which architecture style applies? | Bounded contexts, package roles, Command/Query/Result semantics, Value Object vs Entity |
| Consumption contract | `using-jfoundry` | How should a business project use the selected jfoundry release? | Capability selection, landing after an architecture is chosen, anti-reinvention, routing, project-side ArchUnit obligations |
| Versioned framework fact | selected jfoundry release documentation or source | What is true of this jfoundry version? | Maven coordinates, properties, method signatures, exception mechanics, auto-configuration, runtime diagnostics, compatibility matrices, starter catalogues |

If a sentence would have to change when jfoundry ships a new minor or patch, it is a versioned
framework fact. Document it in jfoundry, then keep only a pointer in `using-jfoundry`.

`maintain-jfoundry-framework` reports `downstream contract: review` when a jfoundry change
affects this consumption contract. A release or `downstream contract: none` is not a sync trigger.

Keep in `using-jfoundry`:

- Whether a capability is selected, and where it lands in the already chosen architecture.
- What the project must not reinvent, named as a stable contract rather than an API walkthrough.
  Examples: do not invent a `UnitOfWork` port; do not create a parallel business-exception hierarchy;
  do not name every persistence adapter a `Repository`.
- Version-aware routing to the selected JFoundry release documentation.
- Project-side verification that the consumption contract is kept, such as ArchUnit obligations.

Do not keep in `using-jfoundry`:

- Maven coordinates, BOM versions, starter lists, or compatibility matrices.
- Configuration properties, auto-configuration class names, or Native Image hints.
- Method signatures, checked-versus-unchecked exception declarations, or call sequences.
- Runtime internals such as whether an HTTP exception handler logs a cause.
- A project-local incident, investigation, or workaround, unless it has become a stable downstream
  contract that every affected project must follow.

Stable JFoundry type names may appear when they identify a landing or an anti-reinvention rule
(`TransactionRunner`, `DomainException`, `AggregateRepository`). Route their exact semantics and
version-specific mechanics to the selected release documentation. Prefer “use the selected
release's `TransactionRunner`; do not wrap it” over copying `run` / `call` signatures or exception
models into the skill.

Keep framework-neutral package, command/query, and type-semantics rules in
`domain-architecture-guidance`. Do not grow `using-jfoundry` into a second architecture skill or a
lagging copy of the jfoundry manual.

Before adding or tightening guidance after a project incident:

1. Classify the finding against the three layers above. Do not patch `using-jfoundry` by default.
2. If the framework is incomplete or misleading, change jfoundry documentation or code first. The
   skill may then add a route or an anti-reinvention sentence, not a copy of the new API.
3. If the finding is framework-neutral architecture, edit `domain-architecture-guidance` or
   `domain-modeling` instead.
4. If the finding is project-local, leave it in that project. Do not promote it into the plugin.
5. Reject a draft sentence that contains a method name, property key, exception package, starter
   coordinate, or “this project just hit”, unless the method or type name is required to name a
   consumption contract and the mechanics are routed upstream.
6. After a jfoundry API or runtime change, update jfoundry first, then delete any copied fact from
   `using-jfoundry` rather than chasing the new signature there.

## using-flowkit Maintenance

`using-flowkit` is a consumption contract for downstream applications that adopt FlowKit.
It is not a FlowKit manual, not a second architecture skill, and not a place to freeze one
project's incident into a universal rule. Keep these instructions in this repository-root
`AGENTS.md`; do not add a per-skill `AGENTS.md`.

Keep in `using-flowkit`:

- Which capability shape is selected (`runtime`, `admin`, `failover-redis`, or `COEXIST`),
  whether a runtime adapter is selected, and where it lands in the application.
- Who owns identity when `admin` is selected: FlowKit or the host.
- What the project must not reinvent: the shell, theme, system pages, route registration,
  permission catalog, composite translations, reverse-proxy `public-path-prefix` rewriting,
  AOT standalone route prototype wiring, and fenced Redis session failover.
- Version-aware routing to the selected FlowKit release documentation.
- Which shared administration page pattern a business view uses, and which interaction
  states that view must cover. Route pattern APIs to the selected release documentation.
- Session failover boundaries (`SessionScopeMatcher` modes, same-origin cookie isolation,
  `FlowBeanResolver`, stateful view serialization, and `StateNode` sensitive-state rules).
- Runtime branching: Spring Boot is the only supported runtime today; the skill structure
  allows future `helidon-runtime.md` or `quarkus-runtime.md` references without restructuring.

Do not keep in `using-flowkit`:

- Maven coordinates, BOM versions, or starter lists.
- Sign-in modes, database products, and schema-migration mechanics.
- Configuration property keys, default values, or auto-configuration class names.
- Method signatures, API call sequences, or Vaadin component internals.
- A project-local incident, investigation, or workaround, unless it has become a stable
  downstream contract that every affected project must follow.
- A consumer appearance or visual-language choice. FlowKit ships Aura; business modules
  do not restyle it.

A FlowKit release does not by itself require a skill change. Update `using-flowkit` only
when a consumption rule becomes false or a new anti-reinvention rule appears.
`maintain-flowkit` reports `downstream contract: review` for that case. A release or
`downstream contract: none` is not a sync trigger.

Stable FlowKit type names may appear when they identify a landing or an anti-reinvention rule
(`AdminModule`, `AdminPage`, `AdminHostLayout`, `AdminModuleViewAnchor`, `FlowRoutePrototype`,
`FlowBeanResolver`, `SessionScopeMatcher`). Route their exact semantics and version-specific
mechanics to the selected release documentation.

## Source Policy

Prefer foundational and broadly recognized sources for architecture claims:

- Eric Evans for DDD concepts.
- Alistair Cockburn for Hexagonal Architecture / Ports and Adapters.
- Martin Fowler for enterprise application patterns and CQRS discussion.
- Greg Young for CQRS-specific material.
- Jeffrey Palermo for Onion Architecture.
- Robert C. Martin's Clean Architecture article only for dependency direction and independence principles.
- jMolecules as the main practical Java/Kotlin reference.
- Microsoft architecture guidance for pragmatic .NET/backend implementation.
- ArchUnit and ArchUnitNET as architecture validation tools.

Do not treat Herberto Graca's "Explicit Architecture" as an authoritative model. It may be mentioned only as an opinionated synthesis.

Do not treat Clean Architecture as a wholly new, standalone architecture. Use it cautiously as a synthesis and terminology bridge for dependency direction and independence principles.

## Git Workflow

- Before starting each task, run `git fetch origin` and create its branch explicitly from the
  updated `origin/main` with `git switch --no-track -c huangxiao/<topic> origin/main`. Never
  branch from another feature branch, an implicit `HEAD`, or a potentially stale local `main`.
- Before integrating, fetch again and run `git rebase origin/main` on the topic branch. If the
  branch inherited unrelated commits, identify the last inherited commit and use
  `git rebase --onto origin/main <last-inherited-commit>` to replay only the intended work.
  Resolve conflicts during rebase and rerun the relevant checks.
- Verify that `git merge-base --is-ancestor origin/main HEAD` succeeds, inspect
  `git log --oneline origin/main..HEAD` for the intended commits, and require
  `git rev-list --merges origin/main..HEAD` to be empty. Review the diff as well.
- After rebasing, prefer GitHub's **Squash and merge** for pull requests so each PR lands
  as one logical commit. Use **Rebase and merge** when individual commits should be preserved.
  For direct pushes, advance `main` by fast-forward only. Never create a merge commit.
- If `origin/main` advances before integration, fetch, rebase, and verify again. Never rewrite
  published `main` history without explicit user authorization.
- After integration, retire the topic branch and start the next task from a freshly fetched
  `origin/main`. A squash commit does not preserve the original commits as ancestors.

### Commit Messages

- Follow [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/)
  for every new commit, including the final squash commit. Use `<type>[optional scope][!]: <description>`,
  for example `docs(workflow): clarify release tagging`.
- Use `feat` for new features and `fix` for bug fixes. Choose a descriptive type such as
  `docs`, `test`, or `refactor` for other changes. Put an optional scope in parentheses.
- Separate the subject, optional body, and optional footers with blank lines. Mark breaking
  changes with `!` immediately before the colon or a `BREAKING CHANGE: <description>` footer.
- This repository requires English only for commit subjects, bodies, and footer prose.
  Preserve names, identifiers, paths, and URLs verbatim. Do not append translations.
- Write PR titles and descriptions, annotated tag messages, and release notes in English.
  Use a Conventional Commit subject for the PR title. Before merging, review the full
  generated squash message, including any text copied from the PR or individual commits.

## Editing Rules

- Keep each skill's `SKILL.md` concise. Put detailed guidance in that skill's `references/`.
- Keep references one level below the skill directory and link them directly from `SKILL.md`.
- Keep workflow routing scenarios in `tests/fixtures/workflow-scenarios.md`. They are maintainer
  checks, not a consumer reference. Do not link them from a skill.
- Keep examples short and labeled as sketches. They should demonstrate translation choices, not prescribe a universal project template.
- Keep plugin maintenance instructions in this repository-root `AGENTS.md`. Do not add per-skill `AGENTS.md` files.
- Preserve the distinction between foundational sources, implementation guidance, opinionated synthesis, and framework conventions.
- Preserve architecture constraints when a project explicitly chooses Layered, Onion, Hexagonal / Ports and Adapters, or CQRS.
- Do not introduce universal rules such as mandatory CQRS, mandatory Event Sourcing, mandatory repository abstractions, mandatory folder structures, or mandatory jfoundry adoption.
- Distinguish DDD core discipline from optional implementation preferences. Once a project chooses DDD, ubiquitous language, bounded-context meaning, invariant protection, identity/value distinction, and domain behavior placement should be treated as real design constraints.
- Use "usually", "when justified", or "in this architecture" for context-dependent guidance.
- Keep guidance language-neutral where possible, then translate into ecosystem-specific advice.
- Do not make jMolecules a cross-language implementation mandate.
- Do not make ArchUnit or ArchUnitNET sources of architecture rules; they validate rules chosen from architecture and codebase context.

## Documentation Rules

- Update both `README.md` and `README_ZH.md` for user-facing changes.
- Keep English and Chinese READMEs aligned in meaning, even if not line-by-line translations.
- Treat `README_ZH.md` as a Chinese document: write explanatory prose, headings, labels, and
  descriptions in Chinese. Retain English only for proper nouns, product and project names,
  commands, file paths, code identifiers, protocol field values, standard technical abbreviations,
  and formal source or library names when translating them would reduce precision. For example,
  keep `Codex`, `Claude Code`, `DDD`, `CQRS`, `jfoundry`, `JSON Schema`, shell commands, and
  repository paths; translate ordinary words such as `marketplace`, `skill`, `contract`,
  `summary/full`, `consumer`, and `reference` into Chinese. Review `README_ZH.md` for accidental
  English prose whenever it is updated.
- Do not commit files under `docs/superpowers/`. They are local process artifacts and are
  intentionally ignored. Never force-add them; unstage any accidentally added files before commit.
- In this plugin repository, treat generated handoff, design, and plan documents under
  `docs/domain-architecture/` as local workflow artifacts by default. Do not commit them unless the
  user explicitly requests that the artifact itself be versioned. The documented runtime output
  location for business projects does not make those generated outputs part of this plugin's source
  distribution.
- Keep installation instructions plugin-first and compatible with Codex `.agents/plugins` and Claude Code plugin workflows.
- Prefer the repo-local marketplace workflow over loose user-level skill copying.
- Mention raw `skills/` installation only as a fallback for agents without plugin support.
- Avoid marketing claims. State scope and limits clearly.

## Changelog

Record notable user-facing changes in English in [CHANGELOG.md](CHANGELOG.md)
under `Unreleased` in the same change. Use only populated sections in this order:
`Security`, `Removed`, `Changed`, `Deprecated`, `Fixed`, `Added`. Describe the effect
on users, mark incompatible entries with **Breaking:** and link substantial
migration steps. Omit internal work and routine dependency updates unless users
need to act. Run `python3 scripts/changelog.py check` before submitting.

Use the canonical manifest version without Codex build metadata. For stable releases, run `python3 scripts/changelog.py prepare X.Y.Z` once
before committing the version change. Review `python3 scripts/changelog.py notes vX.Y.Z`
and include the dated changelog in the release commit.

## Versioning

- Use one canonical SemVer release version for the plugin. Keep it synchronized across
  `.claude-plugin/plugin.json`, both version fields in `.claude-plugin/marketplace.json`, and the
  base version before `+` in `.codex-plugin/plugin.json`.
- Treat a version edit as incomplete when it changes only one side. Update all four fields in the
  same change. Codex and Claude install from different manifests and do not correct each other.
- Increment `MAJOR` for incompatible public plugin or result-contract changes, `MINOR` for
  backward-compatible capabilities, skills, or result sections, and `PATCH` for compatible fixes
  and clarifications. While the plugin is below `1.0.0`, use the next `MINOR` for incompatible
  public contract changes and document the migration.
- Keep the Codex version in the form `<release-version>+codex.<cachebuster>`. The suffix is build
  metadata used to invalidate Codex caches; it is not an independent release version and must not
  be used instead of a SemVer increment.
- Refresh the Codex cachebuster whenever changed plugin content or metadata is prepared for Codex
  installation. Do not change the canonical release version solely to refresh a local cache.
- Include one version increment and its dated changelog entry in the same release PR.
  Run `python3 -B -m unittest discover -s tests` and
  `python3 -B -m scripts.plugin_release check origin/main` on the branch before merging.
- The plugin release workflow checks pull requests and pushes to `main`. Only a change
  to the canonical version on `main` publishes an annotated `vX.Y.Z` tag and a GitHub
  Release from that entry. Codex cache metadata is excluded from the tag.
- To recover a failed publication, rerun the original workflow on the original commit.
  A matching tag can be reused. Investigate a conflicting tag without moving or deleting it.
  Published releases are left intact.

## Validation

After editing skill metadata or `SKILL.md`, validate every checked-in skill:

```bash
for skill in skills/*; do
  python3 /Users/huangxiao/.codex/skills/.system/skill-creator/scripts/quick_validate.py "$skill"
done
```

Before publishing, check:

- `.codex-plugin/plugin.json` validates with the Codex plugin validator.
- `.claude-plugin/plugin.json` validates with `claude plugin validate`.
- `.agents/plugins/marketplace.json` remains present and points at the repository root plugin.
- `.claude-plugin/marketplace.json` remains present and validates with `claude plugin validate --strict`.
- All release-version fields agree, excluding the Codex `+codex.<cachebuster>` suffix.
  `tests/plugin/test_marketplace.py` enforces this; run it when editing any manifest version,
  not only before publishing.
- Every `skills/*/SKILL.md` has valid YAML frontmatter with `name` and `description`.
- `domain-architecture-workflow` does not hard-depend on superpowers or any other external workflow skill.
- `tests/fixtures/workflow-scenarios.md` is not linked from `skills/domain-architecture-workflow/SKILL.md`.
- `domain-modeling` contains modeling workflow and output protocol guidance without framework assumptions.
- `domain-architecture-guidance/references/source-policy.md` explains source hierarchy and cautions around Explicit Architecture and Clean Architecture.
- `domain-architecture-guidance/references/architecture-constraints.md` separates DDD modeling concepts from Layered, Onion, Hexagonal / Ports and Adapters, and CQRS structural rules.
- `domain-architecture-guidance/references/architecture-testing.md` requires every architecture rule to be proven live: a matched production scope and a failing counterexample.
- `domain-architecture-guidance/references/hexagonal-architecture.md` records one inbound access policy for all primary adapter kinds, and `package-and-type-semantics.md` keeps `*Lookup`, `*Gateway`, and `*Port` distinct.
- `using-jfoundry` remains a downstream business project skill, not a framework-maintenance skill.
- This `AGENTS.md` forbids `using-jfoundry` from duplicating versioned JFoundry implementation facts and requires routing them to the selected release.
- `using-jfoundry/references/exception-handling.md` distinguishes expected remote outcomes from technical access failures and keeps business protocol interpretation out of jfoundry core.
- `README.md` and `README_ZH.md` mention all shipped skills.
