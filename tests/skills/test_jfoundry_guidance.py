import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
USING_JFOUNDRY = ROOT / "skills" / "using-jfoundry"
ARCHITECTURE_GUIDANCE = ROOT / "skills" / "domain-architecture-guidance"
WORKFLOW = ROOT / "skills" / "domain-architecture-workflow"
PACKAGE_SEMANTICS = ARCHITECTURE_GUIDANCE / "references" / "package-and-type-semantics.md"
PERSISTENCE = USING_JFOUNDRY / "references" / "persistence-data-mappers.md"
REPOSITORIES = USING_JFOUNDRY / "references" / "repository-and-read-contracts.md"
TESTING = USING_JFOUNDRY / "references" / "testing.md"


class JFoundryGuidanceTests(unittest.TestCase):
    def test_framework_stores_check_database_support_and_transaction_ownership(self):
        for name in ("outbox-inbox.md", "workflow.md", "idempotency.md"):
            with self.subTest(reference=name):
                text = " ".join((USING_JFOUNDRY / "references" / name).read_text().lower().split())
                for requirement in ("database product", "transaction connection", "joint rollback"):
                    self.assertIn(requirement, text)

    def test_workflow_replacement_is_checked_across_specialists(self):
        modeling = ROOT / "skills/domain-modeling"
        for skill, reference, evidence in [
            (modeling, "review-and-antipatterns.md", "business outcome"),
            (ARCHITECTURE_GUIDANCE, "backend-guidance.md", "replacement test"),
            (WORKFLOW, "implementation-planning.md", "one active writer"),
            (USING_JFOUNDRY, "workflow.md", "unknown outcome"),
        ]:
            with self.subTest(skill=skill.name):
                routing = (skill / "SKILL.md").read_text()
                self.assertIn(f"references/{reference}", routing)
                self.assertIn("workflow engine", routing.lower())
                detail = (skill / "references" / reference).read_text()
                self.assertIn(evidence, detail.lower())
        lookup = (USING_JFOUNDRY / "references/upstream-documentation.md").read_text()
        self.assertIn("capabilities/workflow.md", lookup)

    def test_shared_rules_cross_all_three_phases_with_framework_choices_in_landing(self):
        modeling = ROOT / "skills/domain-modeling"
        for skill, reference in (
            (modeling, "modeling-output.md"),
            (ARCHITECTURE_GUIDANCE, "backend-guidance.md"),
            (USING_JFOUNDRY, "architecture.md"),
        ):
            with self.subTest(skill=skill.name):
                routing = (skill / "SKILL.md").read_text().lower()
                self.assertIn("shared rule", routing)
                self.assertIn(f"references/{reference}", routing)
        for reference in (
            modeling / "references/modeling-output.md",
            ARCHITECTURE_GUIDANCE / "references/architecture-result.md",
            USING_JFOUNDRY / "references/implementation-guidance-result.md",
        ):
            with self.subTest(reference=reference.name):
                text = reference.read_text()
                self.assertIn("shared rule", text.lower())
                if USING_JFOUNDRY not in reference.parents:
                    for term in ("`Specification`", "`Requirement`", "`StateMachine`"):
                        self.assertNotIn(term, text)

    def test_lifecycle_rules_stay_with_the_aggregate_and_route_to_the_selected_release(self):
        references = USING_JFOUNDRY / "references"
        routing = (USING_JFOUNDRY / "SKILL.md").read_text()
        guidance = (references / "architecture.md").read_text()
        lookup = (references / "upstream-documentation.md").read_text()
        self.assertIn("Lifecycle transitions", routing)
        for concept in ("StateMachine", "Specification", "aggregate", "selected release"):
            self.assertIn(concept, guidance)
        self.assertIn("modeling/state-machine.md", lookup)
        for api in ("StateMachineBuilder.", ".tryFire(", ".availableEvents("):
            self.assertNotIn(api, guidance)

    def test_action_decisions_separate_rules_from_application_and_client_responsibilities(self):
        architecture = (ARCHITECTURE_GUIDANCE / "references" / "backend-guidance.md").read_text()
        modeling = (ROOT / "skills/domain-modeling/references/review-and-antipatterns.md").read_text()
        landing = (USING_JFOUNDRY / "references" / "architecture.md").read_text()
        self.assertIn("Application decisions", architecture)
        for concept in ("authorized facts", "missing evidence", "command execution", "stale"):
            self.assertIn(concept, architecture)
        self.assertIn("rejection priority", modeling)
        self.assertNotIn("jfoundry", modeling.lower())
        self.assertIn("ordered specifications", landing)
        decisions = landing.partition("### Application decisions and reusable rules")[2].split("\n## ", 1)[0]
        for capability in ("`Specification`", "`Requirement`", "`StateMachine`"):
            self.assertIn(capability, decisions)
        self.assertIn("selected release", landing)
        self.assertNotIn(".firstRejection(", landing)

    def test_architectural_unit_landing_keeps_calling_policy_explicit(self):
        text = " ".join((USING_JFOUNDRY / "references" / "architecture.md").read_text(encoding="utf-8").split())
        for required in (
            "In-Process Architectural Units",
            "native jMolecules",
            "split verification recipe",
            "calling unit's application code",
            "explicitly permits its application role",
            "composition root outside every business unit",
            "Each unit owns the contract models",
            "selected release's architecture-rule guide",
        ):
            self.assertIn(required, text)

    def test_architectural_unit_testing_keeps_exclusions_narrow(self):
        text = " ".join(TESTING.read_text(encoding="utf-8").split())
        for required in (
            "unit declarations exist",
            "project allowlist rule",
            "unit boundary check only",
            "remain under role rules",
            "boundary violation are still reported",
            "cycles within each unit",
            "stored-state ownership",
        ):
            self.assertIn(required, text)
        lookup = (USING_JFOUNDRY / "references" / "upstream-documentation.md").read_text(encoding="utf-8")
        self.assertIn("separate role/boundary verification", lookup)

    def test_skills_route_versioned_rule_apis_and_coordinates_upstream(self):
        for path in (ROOT / "skills").rglob("*"):
            if not path.is_file() or path.suffix not in (".md", ".txt"):
                continue
            with self.subTest(path=str(path.relative_to(ROOT))):
                text = path.read_text(encoding="utf-8")
                self.assertNotIn("withScope", text)
                self.assertNotIn("JFoundryRules", text)
                self.assertNotRegex(text, r"\b(?:io|org|com|net)\.[A-Za-z][\w.-]*:[A-Za-z][\w.-]*")

    def test_persistence_reference_requires_preflight(self):
        text = PERSISTENCE.read_text(encoding="utf-8")
        self.assertIn("Aggregate Persistence Preflight", text)
        for required in (
            "List aggregate roots",
            "domain aggregate repository contract",
            "add / modify / remove",
            "non-aggregate read, store, CAS, lease, or history contract",
            "Repository suffix",
            "which context owns each one",
            "MyBatis-Plus `@TableName`",
            "JPA `@Table`",
        ):
            self.assertIn(required, text)

    def test_architecture_guidance_routes_package_semantics_preflight(self):
        text = (ARCHITECTURE_GUIDANCE / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("package-and-type-semantics.md", text)
        self.assertIn("Package And Type Semantics Preflight", text)

    def test_package_semantics_reference_requires_preflight_and_naming_matrix(self):
        text = PACKAGE_SEMANTICS.read_text(encoding="utf-8")
        for required in (
            "Package And Type Semantics Preflight",
            "Package Granularity Signals",
            "Type Semantics Inventory",
            "Naming Contract Matrix",
            "`*Request`, `*Response`",
            "Repository",
            "Gateway",
            "Client",
        ):
            self.assertIn(required, text)

    def test_workflow_planning_gates_package_and_type_semantics(self):
        text = (WORKFLOW / "references" / "implementation-planning.md").read_text(encoding="utf-8")
        self.assertIn("Package And Type Semantics Preflight", text)
        self.assertIn("architecture tests", text)

    def test_package_semantics_requires_primary_port_contract_preflight(self):
        text = PACKAGE_SEMANTICS.read_text(encoding="utf-8")
        self.assertIn("Primary Port Contract Vocabulary Preflight", text)
        for required in (
                "`*Input` must not coexist with `*Command`",
                "`*Command` must reside in a `port.in.command`",
                "`*Query` must reside in a `port.in.query`",
                "`*Result` must reside in a `port.in.result`",
                "application code must not own `*Request` / `*Response` models",
        ):
            self.assertIn(required, text)

    def test_naming_contract_keeps_lookup_gateway_and_port_distinct(self):
        text = PACKAGE_SEMANTICS.read_text(encoding="utf-8")
        for required in (
            "| `*Lookup` |",
            "Command-side fact read",
            "| `*Gateway` |",
            "another bounded context",
            "| `*Port` |",
            "the exception, not the default",
            "`Port` is not a fallback",
            "`Repository`, `Store`, `Lookup`, `QueryPort`, `Gateway`, `Port`, `Adapter`, and `Client`",
            "Group them by target system or stored state",
        ):
            self.assertIn(required, text)

    def test_jfoundry_landing_uses_the_recorded_inbound_access_policy_and_role_coverage(self):
        text = " ".join((USING_JFOUNDRY / "references" / "architecture.md").read_text(encoding="utf-8").split())
        for required in (
            "recorded inbound access policy",
            "do not assume a native rule enforces it",
            "not its sub-packages",
            "marks no business type",
            "role coverage assertions",
        ):
            self.assertIn(required, text)
        template = (USING_JFOUNDRY / "assets/templates/structure/hexagonal-package-structure.txt").read_text(
            encoding="utf-8"
        )
        self.assertIn("recorded inbound access policy", template)
        self.assertIn("applies only to the types declared in that package", template)
        first_use = (USING_JFOUNDRY / "references" / "first-use.md").read_text(encoding="utf-8")
        self.assertIn("A package annotation covers only that package", first_use)

    def test_jfoundry_testing_requires_rule_coverage(self):
        text = " ".join(TESTING.read_text(encoding="utf-8").split())
        for required in (
            "## Rule Coverage",
            "A count of zero means the role rules check nothing there",
            "re-prove the rules after a package rename",
            "not only the technology-annotated ones",
            "negative fixture for the policy",
            "`Store`, `Lookup`, `QueryPort`",
        ):
            self.assertIn(required, text)

    def test_jfoundry_java_edit_reads_baseline_plus_one_concern(self):
        text = (USING_JFOUNDRY / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("references/java-baseline.md", text)
        self.assertIn("Do not read the other references", text)
        self.assertIn("references/persistence-data-mappers.md", text)
        self.assertIn("references/repository-and-read-contracts.md", text)
        self.assertNotIn(
            "Read `references/implementation-guidance-result.md` for setup, modification, or framework-landing work.",
            text,
        )

    def test_workflow_scenarios_are_not_a_consumer_reference(self):
        skill = (WORKFLOW / "SKILL.md").read_text(encoding="utf-8")
        self.assertNotIn("workflow-scenarios.md", skill)
        self.assertFalse((WORKFLOW / "references" / "workflow-scenarios.md").exists())
        fixture = ROOT / "tests" / "fixtures" / "workflow-scenarios.md"
        self.assertTrue(fixture.is_file())
        text = fixture.read_text(encoding="utf-8")
        self.assertIn("## Scenario 25:", text)
        self.assertIn("## Scenario 26:", text)
        self.assertIn("## Scenario 27:", text)

    def test_jfoundry_exception_guidance_requires_preflight_and_guardrails(self):
        text = (USING_JFOUNDRY / "references" / "exception-handling.md").read_text(encoding="utf-8")
        self.assertIn("Exception And Problem Contract Preflight", text)
        for required in (
                "extend `DomainException` or `ApplicationException`",
                "parallel business-exception hierarchy",
                "`ProblemDetailsExceptionHandler`",
                "`@RestControllerAdvice` / `@ControllerAdvice`",
                "legacy protocol compatibility",
                "retryability",
                "polling, reconciliation, and recovery loop",
                "architecture test",
        ):
            self.assertIn(required, text)

    def test_jfoundry_exception_guidance_owns_remote_business_rejection(self):
        text = (USING_JFOUNDRY / "references" / "exception-handling.md").read_text(encoding="utf-8")
        for required in (
                "business-failure envelope",
                "normalize protocol-level failures inside the SDK",
                "must not by itself select retryability",
                "mean absence on one endpoint and rejection on another",
                "must state the remote business reason",
                "deterministic remote rejections",
                "not retryable",
                "interpreted per endpoint",
        ):
            self.assertIn(required, text)

    def test_jfoundry_exception_guidance_locates_structured_invalid_input(self):
        text = (USING_JFOUNDRY / "references" / "exception-handling.md").read_text(encoding="utf-8")
        for required in (
                "client-visible detail is the only diagnostic",
                "section, the rule identity when the item has one, and the field",
                "Do not include the rejected value",
                "Catch a JDK exception only at the call that throws it",
                "Do not catch `IllegalArgumentException` around an entire validation method",
                "names its section, rule identity, and field",
        ):
            self.assertIn(required, text)

    def test_jfoundry_testing_requires_exception_and_problem_rules(self):
        text = TESTING.read_text(encoding="utf-8")
        self.assertIn("Exception and problem mapping rules", text)
        for required in (
                "DomainException",
                "ApplicationException",
                "@RestControllerAdvice",
                "@ControllerAdvice",
                "ProblemDetailsExceptionHandler",
                "ProblemMapper",
                "log-and-continue semantics",
        ):
            self.assertIn(required, text)

    def test_workflow_planning_gates_exception_and_problem_contract(self):
        text = (WORKFLOW / "references" / "implementation-planning.md").read_text(encoding="utf-8")
        self.assertIn("Exception And Problem Contract Preflight", text)


    def test_jfoundry_architecture_keeps_persistence_out_of_runtime_assembly(self):
        text = (USING_JFOUNDRY / "references" / "architecture.md").read_text(encoding="utf-8")
        for required in (
            "Keep JDBC, mappers, and other persistence implementations in outer adapters",
            "runtime assembly package may construct those adapters",
            "must not own the SQL",
        ):
            self.assertIn(required, text)

    def test_jfoundry_architecture_requires_domain_type_marker_preflight(self):
        text = (USING_JFOUNDRY / "references" / "architecture.md").read_text(encoding="utf-8")
        self.assertIn("Domain Type Marker Preflight", text)
        for required in (
            "Identifier",
            "ValueObject",
            "BaseAggregateRoot",
            "BaseEntity",
            "DomainEvent",
            "vacuous",
        ):
            self.assertIn(required, text)

    def test_jfoundry_testing_requires_non_vacuous_domain_semantic_rules(self):
        text = TESTING.read_text(encoding="utf-8")
        self.assertIn("Domain type semantics and naming rules", text)
        for required in (
            "Identifier",
            "ValueObject",
            "DomainEvent",
            "marker coverage",
            "`Request`, `Response`",
            "Gateway",
            "Client",
        ):
            self.assertIn(required, text)

    def test_skill_routes_persistence_preflight_before_implementation(self):
        text = (USING_JFOUNDRY / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("complete the Aggregate Persistence Preflight", text)

    def test_repository_reference_links_preflight_and_read_contracts(self):
        text = REPOSITORIES.read_text(encoding="utf-8")
        self.assertIn("Aggregate Persistence Preflight", text)

    def test_testing_reference_requires_repository_semantic_rules(self):
        text = TESTING.read_text(encoding="utf-8")
        self.assertIn("Repository naming and aggregate adapter rules", text)
        for required in (
            "project-local aggregate inventory",
            "AggregateRepository",
            "MybatisPlusAggregateRepository",
            "direct implementation",
            "Repository suffix",
            "AggregateRepository.findById",
            "Transactional*",
            "TransactionRunner",
            "project-local transaction port",
            "must not depend on aggregate types or aggregate repositories",
            "stored-state ownership record",
            "MyBatis-Plus `@TableName`",
        ):
            self.assertIn(required, text)

    def test_persistence_reference_requires_transaction_boundary_for_tracked_loads(self):
        text = PERSISTENCE.read_text(encoding="utf-8")
        for required in (
            "findById",
            "TransactionRunner",
            "UnitOfWork",
            "Transactional*",
            "outbound HTTP",
            "lookup or snapshot contract",
        ):
            self.assertIn(required, text)

    def test_spring_runtime_requires_transaction_runner_methods(self):
        text = (USING_JFOUNDRY / "references" / "spring-runtime.md").read_text(encoding="utf-8")
        for required in (
            "TransactionRunner",
            "`run` / `call`",
            "UnitOfWork",
            "`Transactions` helper",
        ):
            self.assertIn(required, text)
        self.assertNotIn("runUnchecked", text)
        self.assertNotIn("callUnchecked", text)
        self.assertNotIn("JobRunr", text)

    def test_repository_reference_distinguishes_tracked_loads_from_lookups(self):
        text = REPOSITORIES.read_text(encoding="utf-8")
        for required in (
            "tracked load",
            "TransactionRunner",
            "lookup contract",
        ):
            self.assertIn(required, text)

    def test_root_agents_keep_using_jfoundry_from_copying_jfoundry(self):
        text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for required in (
            "thin consumption contract",
            "using-jfoundry Maintenance",
            "### Three Layers",
            "Versioned framework fact",
            "method signatures",
            "project-local",
            "Do not add per-skill `AGENTS.md`",
        ):
            self.assertIn(required, text)
        self.assertFalse((USING_JFOUNDRY / "AGENTS.md").exists())

    def test_workflow_requires_fail_fast_startup_config_validation_across_runtimes(self):
        text = (USING_JFOUNDRY / "references" / "workflow.md").read_text(encoding="utf-8")
        for required in (
            "Spring Boot",
            "Quarkus",
            "Helidon MP",
            "fail-fast at startup",
            "unknown or flattened keys",
            "silently falling back to defaults",
        ):
            self.assertIn(required, text)

    def test_workflow_and_persistence_forbid_n_plus_one_write_loops(self):
        workflow_text = " ".join((USING_JFOUNDRY / "references" / "workflow.md").read_text(encoding="utf-8").split())
        for required in (
            "N+1 SQL writes",
            "bounded batch statements",
            "datasource-level SQL observation",
        ):
            self.assertIn(required, workflow_text)
        persistence_text = " ".join(PERSISTENCE.read_text(encoding="utf-8").split())
        for required in (
            "Avoid N+1 SQL writes inside a transaction",
            "JDBC batch execution",
            "changed rows",
        ):
            self.assertIn(required, persistence_text)

    def test_idempotency_guidance_covers_modes_reconciler_migrations_and_problem_details(self):
        skill = (USING_JFOUNDRY / "SKILL.md").read_text(encoding="utf-8")
        guide = (USING_JFOUNDRY / "references" / "idempotency.md").read_text(encoding="utf-8")
        lookup = (USING_JFOUNDRY / "references" / "upstream-documentation.md").read_text(encoding="utf-8")
        exceptions = (USING_JFOUNDRY / "references" / "exception-handling.md").read_text(encoding="utf-8")
        testing = TESTING.read_text(encoding="utf-8")

        self.assertIn("references/idempotency.md", skill)
        self.assertIn("capabilities/idempotency.md", lookup)
        self.assertIn("IdempotencyOutcomeUnknownException", exceptions)
        self.assertIn("command idempotency", testing.lower())

        for required in (
            "IdempotencyExecutor",
            "CommandFingerprint",
            "JSON result summary",
            "never use Java native serialization",
            "Mode A: Local Transactional Writes",
            "transaction connection",
            "joint rollback",
            "IdempotencyConflictException",
            "Mode B: External Remote Side-Effect Writes",
            "Never wrap outbound remote calls inside a local database transaction",
            "`IN_PROGRESS`",
            "`FAILED_RETRYABLE`",
            "`OUTCOME_UNKNOWN`",
            "Forbid blind automatic replay",
            "IdempotencyInProgressException",
            "IdempotencyOutcomeUnknownException",
            "IdempotencyReconciler",
            "does not auto-create database tables",
            "(scope, idempotency_key)",
            "Spring Boot",
            "Quarkus",
            "Helidon MP",
            "fail-fast at startup",
            "unknown or flattened keys",
            "RFC 9457",
            "`409`",
        ):
            self.assertIn(required, " ".join(guide.split()))

        for forbidden in (
            "jfoundry-idempotency-core",
            "jfoundry-idempotency-jdbc",
            "jfoundry-idempotency-jpa-spring-boot-starter",
            "jfoundry-idempotency-mybatis-plus-spring-boot-starter",
            "jfoundry-dependencies",
            "jfoundry.idempotency.table-name",
            "DevCloud",
            "Element UI",
        ):
            self.assertNotIn(forbidden, guide)

    def test_framework_schema_verification_and_table_prefix_alignment_are_documented(self):
        lookup = (USING_JFOUNDRY / "references" / "upstream-documentation.md").read_text(encoding="utf-8")
        self.assertIn("persistence/schema-management.md", lookup)
        self.assertIn("capabilities/observability.md", lookup)

        for name in ("idempotency.md", "outbox-inbox.md", "workflow.md"):
            with self.subTest(reference=name):
                text = " ".join((USING_JFOUNDRY / "references" / name).read_text(encoding="utf-8").split())
                self.assertIn("table prefix", text.lower())
                self.assertIn("read-only startup schema verification", text.lower())
                self.assertNotIn("customized table name", text.lower())

        dependencies = " ".join((USING_JFOUNDRY / "references" / "dependencies.md").read_text(encoding="utf-8").split())
        self.assertIn("optional framework schema migrator", dependencies.lower())
        self.assertIn("without stacking duplicate wrappers", dependencies.lower())

        testing = " ".join(TESTING.read_text(encoding="utf-8").split())
        self.assertIn("startup framework schema verification", testing.lower())

    def test_using_jfoundry_does_not_hardcode_upstream_framework_versions(self):
        for file in USING_JFOUNDRY.rglob("*.md"):
            text = file.read_text(encoding="utf-8")
            self.assertNotRegex(
                text,
                r"(?i)\bjfoundry\s+v?\d+\.\d+(?:\.\d+)?(?:-SNAPSHOT)?\b",
                str(file),
            )
            self.assertNotRegex(
                text,
                r"\b\d+\.\d+\.\d+(?:-SNAPSHOT)?\b",
                str(file),
            )




if __name__ == "__main__":
    unittest.main()
