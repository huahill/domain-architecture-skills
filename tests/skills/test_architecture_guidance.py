from itertools import product
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
CONSTRAINTS = ROOT / "skills/domain-architecture-guidance/references/architecture-constraints.md"
SKILL = ROOT / "skills/domain-architecture-guidance/SKILL.md"


class ArchitectureGuidanceTests(unittest.TestCase):
    def test_contract_reuse_is_separate_from_driver_access(self):
        rules = (SKILL.parent / "references/hexagonal-architecture.md").read_text()
        self.assertIn("what a driver may reference directly", rules)
        self.assertIn("identifiers, value objects or enums within its own unit", rules)
        self.assertIn("outbound models cannot enter the inbound contract", rules)
        self.assertIn("risk of omitting it and a simpler alternative", SKILL.read_text())
        landing = (ROOT / "skills/using-jfoundry/references/architecture.md").read_text()
        self.assertIn("Check cross-unit public models separately", landing)

    def test_presentation_only_route_and_acceptance_examples(self):
        coordinator = (ROOT / "skills/domain-architecture-workflow/SKILL.md").read_text()
        entry = SKILL.read_text()
        self.assertIn("presentation-only", coordinator)
        self.assertIn("presentation architecture", entry.split("---")[1])
        self.assertNotIn("Apply this skill to client applications only", entry)
        row = next(line for line in entry.splitlines() if line.startswith("| Presentation "))
        self.assertNotIn("backend-guidance", row)
        reference = SKILL.parent / row.split("`")[1]
        guide = reference.read_text()
        self.assertNotRegex(guide, r"\b(Vue|React|Angular|Vaadin|jFoundry|RDC)\b")
        cases = [line.split("|")[1:-1] for line in guide.splitlines()
                 if line.startswith("| Example ")]
        self.assertGreaterEqual(len(cases), 2)
        for _, facts, display, action, counterexample in cases:
            self.assertTrue(all(field.strip() for field in (facts, display, action, counterexample)))
        self.assertIn("read-only", cases[0][1])
        self.assertIn("waiting", cases[0][2])
        self.assertIn("duplicate", cases[1][4])

    def test_shared_rule_review_is_reachable_from_workflow(self):
        workflow = ROOT / "skills/domain-architecture-workflow"
        route = next(line for line in (workflow / "SKILL.md").read_text().splitlines()
                     if "references/implementation-planning.md" in line)
        self.assertIn("reviewing implementation evidence", route)
        plan = (workflow / "references/implementation-planning.md").read_text()
        for requirement in ("existing plan", "each affected entry point", "implementation and test",
                            "independent review", "unverified", "no separate report"):
            with self.subTest(requirement=requirement):
                self.assertIn(requirement, " ".join(plan.split()))

    def test_real_entry_points_and_expected_results_are_independent(self):
        checks = {
            "domain-modeling/references/modeling-output.md":
                ["boundary case", "observable outcome"],
            "domain-architecture-guidance/references/backend-guidance.md":
                ["expected outcome from the business rule", "real entry points", "semantic review"],
            "using-jfoundry/references/architecture.md":
                ["production predicate", "prevented side effect"],
            "domain-architecture-workflow/references/implementation-planning.md":
                ["counterexample", "self-review", "required evidence"],
        }
        for path, phrases in checks.items():
            text = " ".join((ROOT / "skills" / path).read_text().split())
            for phrase in phrases:
                with self.subTest(path=path, phrase=phrase):
                    self.assertIn(phrase, text)

    def test_dispatch_sketch_checks_all_due_cases_and_rejection_priority(self):
        guidance = (SKILL.parent / "references/backend-guidance.md").read_text()
        header = "| Payment | Hold | Preview | Submit | Due batch |"
        self.assertIn(header, guidance.splitlines())
        table = guidance.split(header, 1)[1].strip().split("\n\n", 1)[0]
        seen = set()
        for row in table.splitlines()[1:]:
            payment, hold, preview, submit, batch = map(str.strip, row.strip("|").split("|"))
            with self.subTest(payment=payment, hold=hold):
                self.assertNotIn((payment, hold), seen)
                seen.add((payment, hold))
                outcome = {"paid": "allow", "unpaid": "unpaid", "unknown": "missing"}[payment]
                if hold == "yes":
                    outcome = "held"
                self.assertEqual((preview, submit), (outcome, outcome))
                self.assertEqual(batch, "include" if outcome == "allow" else "exclude")
        self.assertEqual(seen, set(product(("paid", "unpaid", "unknown"), ("yes", "no"))))

    def test_transaction_boundary_forbids_outbound_calls_without_a_framework(self):
        text = CONSTRAINTS.read_text(encoding="utf-8")
        for required in (
            "## Transaction Boundaries",
            "outbound HTTP, client-SDK, or broker call",
            "any persistence technology",
            "optimistic version check",
            "pessimistic lock",
            "## Bounded Context Crossings",
            "stored state",
            "Package-dependency tests do not see",
        ):
            self.assertIn(required, text)

    def test_skill_routes_the_transaction_rule_to_architecture_constraints(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertIn("Transaction Boundaries", text)
        self.assertIn("outbound HTTP, client-SDK, or broker calls", text)
        self.assertIn("state-changing domain behavior", text)
        self.assertIn("Bounded Context Crossings", text)

    def test_guidance_routes_in_process_unit_decisions(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertIn("references/in-process-unit-boundaries.md", text)
        self.assertIn("callbacks", text)
        self.assertIn("cycle policy", text)

    def test_in_process_units_keep_ownership_and_verification_distinct(self):
        text = " ".join((CONSTRAINTS.parent / "in-process-unit-boundaries.md").read_text(encoding="utf-8").split())
        for required in (
            "project decision, not a default",
            "business capability before",
            "request direction and callbacks separately",
            "Each unit owns the",
            "composition root outside",
            "cycles within each unit",
            "stored-state ownership",
            "semantic coupling",
            "Java And Kotlin Translation Sketch",
            "jmolecules-integrations/issues/418",
            "docs.spring.io/spring-modulith",
        ):
            self.assertIn(required, text)

    def test_guidance_reads_only_matching_references(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertIn("Do not read the skill directory recursively", text)
        self.assertIn("Skip every row that does not match", text)
        self.assertIn("references/architecture-constraints.md", text)
        self.assertIn("the one section for the stack chosen", text)
        self.assertNotIn(
            "Apply source hierarchy from `references/source-policy.md` before citing",
            text,
        )
        self.assertNotIn(
            "Apply backend implementation guidance from `references/backend-guidance.md` when changing code",
            text,
        )

    def test_hexagonal_guidance_records_one_inbound_access_policy(self):
        text = " ".join((CONSTRAINTS.parent / "hexagonal-architecture.md").read_text(encoding="utf-8").split())
        for required in (
            "## Inbound Access Policy",
            "**Port-only**",
            "**Direct application**",
            "applies to every kind of primary adapter",
            "polling workers",
            "a port-only policy needs a project rule",
            "Under the port-only policy, the primary adapter depends on the primary port",
        ):
            self.assertIn(required, text)
        for path in list(CONSTRAINTS.parent.glob("*.md")) + list(
            (ROOT / "skills/using-jfoundry").rglob("*.md")
        ) + list((ROOT / "skills/using-jfoundry").rglob("*.txt")):
            with self.subTest(path=str(path.relative_to(ROOT))):
                self.assertNotIn("primary ports or application services", path.read_text(encoding="utf-8"))
                self.assertNotIn("call a primary port or application service", path.read_text(encoding="utf-8"))

    def test_architecture_testing_requires_proof_that_a_rule_is_live(self):
        text = " ".join((CONSTRAINTS.parent / "architecture-testing.md").read_text(encoding="utf-8").split())
        for required in (
            "## Prove That A Rule Is Live",
            "**Matched scope**",
            "**A failing counterexample**",
            "not only in test fixtures",
            "does not cover other adapters of the same role",
            "reaches only the types declared in that package",
        ):
            self.assertIn(required, text)
        skill = SKILL.read_text(encoding="utf-8")
        self.assertIn("Prove every architecture rule live", skill)
        self.assertIn("Prove That A Rule Is Live in `references/architecture-testing.md`", skill)

    def test_hexagonal_guidance_covers_port_granularity_and_capability_collaboration(self):
        text = " ".join((CONSTRAINTS.parent / "hexagonal-architecture.md").read_text(encoding="utf-8").split())
        for required in (
            "## Port Granularity",
            "One port per operation adds no boundary",
            "no implementer or no consumer is dead code",
            "## Capability Collaboration",
            "through that capability's primary port",
            "cycles at capability granularity",
            "more than about seven dependencies",
            "When a second capability needs the same contract",
        ):
            self.assertIn(required, text)

    def test_package_annotation_reach_and_composition_root_direction_are_explicit(self):
        backend = " ".join((CONSTRAINTS.parent / "backend-guidance.md").read_text(encoding="utf-8").split())
        self.assertIn("does not extend to sub-packages", backend)
        self.assertIn("no business unit may depend on it", backend)
        units = " ".join((CONSTRAINTS.parent / "in-process-unit-boundaries.md").read_text(encoding="utf-8").split())
        self.assertIn("dependency from a business unit to the composition root", units)
        self.assertIn("A package annotation covers only its own package", units)

    def test_command_intent_and_idempotent_replay_cross_boundary_rules(self):
        presentation = " ".join(
            (CONSTRAINTS.parent / "presentation-architecture.md").read_text(encoding="utf-8").split()
        )
        backend = " ".join(
            (CONSTRAINTS.parent / "backend-guidance.md").read_text(encoding="utf-8").split()
        )
        skill = SKILL.read_text(encoding="utf-8")
        self.assertIn("command intent keys", skill)
        self.assertIn("command idempotency and replay", skill)
        for required in (
            "## Command intent and replay",
            "before the user confirms",
            "Pass the fixed intent key unchanged",
            "Never generate a fresh UUID inside the submit callback",
            "local transaction",
            "`OUTCOME_UNKNOWN`",
            "forbid automatic replay",
        ):
            self.assertIn(required, presentation)
        for required in (
            "### Command Intent And Idempotent Replay",
            "before user confirmation",
            "Never generate a fresh UUID inside a submit callback",
            "semantic fingerprint",
            "re-verify caller authorization",
            "same local transaction as the business write",
            "`OUTCOME_UNKNOWN`",
            "forbid automatic replay",
        ):
            self.assertIn(required, backend)
        for text in (presentation, backend, skill):
            for forbidden in (
                "DevCloud",
                "Element UI",
                "postMessage",
                "FlowKit",
                "flowkit-",
                "flowkit.",
                "jfoundry-idempotency",
                "IdempotencyExecutor",
                "FlowCommandIntentRegistry",
            ):
                self.assertNotIn(forbidden, text)


if __name__ == "__main__":
    unittest.main()
