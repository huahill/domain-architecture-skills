import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
USING_VADMIN = ROOT / "skills" / "using-vadmin"


class VAdminGuidanceTests(unittest.TestCase):
    def test_runtime_compatibility_comes_from_the_release_and_host_build(self):
        runtime = (USING_VADMIN / "references" / "spring-boot-runtime.md").read_text(encoding="utf-8")
        anchor = (USING_VADMIN / "references" / "production-anchor.md").read_text(encoding="utf-8")
        self.assertIn("application owns Spring Boot", runtime)
        self.assertIn("compatibility matrix", runtime)
        self.assertIn("untested", runtime)
        self.assertIn("resolved Flow server version", anchor)
        for file in USING_VADMIN.rglob("*.md"):
            text = file.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"(?:Java|Vaadin Flow|Spring Boot) \d+")
            for coordinate in ("vadmin-bom", "vadmin-spring-boot-starter", "vaadin-bom"):
                self.assertNotIn(coordinate, text, str(file))

    def test_self_provided_identity_lands_in_outbound_adapters(self):
        text = (USING_VADMIN / "references" / "identity.md").read_text(encoding="utf-8")
        for required in (
            "Host-supplied identity",
            "secondary adapters",
            "composition-root types",
            "outbound adapter package",
            "must not own SQL",
            "aggregate repositories",
        ):
            self.assertIn(required, text)
        for absent in ("PostgreSQL", "pre-existing local account", "APP_BOOTSTRAP_PASSWORD"):
            self.assertNotIn(absent, text)

    def test_identity_ownership_is_not_a_sign_in_catalog(self):
        skill = (USING_VADMIN / "SKILL.md").read_text(encoding="utf-8")
        result = (USING_VADMIN / "references" / "implementation-guidance-result.md").read_text(encoding="utf-8")
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("who owns identity", skill)
        self.assertNotIn("three strategies", skill)
        self.assertIn("identity: vadmin-owned | host-supplied | undecided", result)
        self.assertNotIn("local-iam | oidc | self-provided", result)
        self.assertIn("Who owns identity: VAdmin or the host.", agents)
        self.assertIn("Sign-in modes, database products, and schema-migration mechanics.", agents)
        self.assertIn("A VAdmin release does not by itself require a skill change.", agents)

    def test_skill_forbids_identity_implementations_in_the_composition_root(self):
        text = (USING_VADMIN / "SKILL.md").read_text(encoding="utf-8")
        for required in (
            "outbound adapters",
            "composition root only wires them",
            "Do not implement VAdmin identity or audit contracts in the composition root",
            "Do not model host IAM tables as the host's aggregate repositories",
        ):
            self.assertIn(required, text)

    def test_first_use_wires_self_provided_identity_from_the_composition_root(self):
        text = (USING_VADMIN / "references" / "first-use.md").read_text(encoding="utf-8")
        self.assertIn("implement VAdmin identity contracts as outbound adapters", text)
        self.assertIn("wire them from the composition root", text)

    def test_business_views_route_to_page_interaction_reference(self):
        skill = (USING_VADMIN / "SKILL.md").read_text(encoding="utf-8")
        module = (USING_VADMIN / "references" / "module-declaration.md").read_text(encoding="utf-8")
        first_use = (USING_VADMIN / "references" / "first-use.md").read_text(encoding="utf-8")
        self.assertIn("references/page-interactions.md", skill)
        self.assertIn("page-interactions.md", module)
        self.assertIn("page-interactions.md", first_use)
        self.assertIn("adding or changing a business administration view", skill)
        self.assertNotIn("Keep domain-specific CSS scoped", module)

    def test_page_interaction_reference_selects_shared_patterns(self):
        text = (USING_VADMIN / "references" / "page-interactions.md").read_text(encoding="utf-8")
        for required in (
            "AdminPageFrame",
            "PageHeader",
            "PageToolbar",
            "DataWorkspace",
            "PagedGrid",
            "CompactDataItem",
            "EditorDialog",
            "DetailDialog",
            "ConfirmationDialog",
            "OperationFeedback",
            "EmptyState",
            "no data",
            "filtered-empty",
            "failure",
            "Aura",
            "selected VAdmin release documentation",
            "Do not add business-module CSS",
            "extend VAdmin",
        ):
            self.assertIn(required, text)
        self.assertNotIn("new AdminPageFrame", text)
        self.assertIn("never use `--lumo-*`", text)

    def test_consumer_visual_language_choice_is_removed(self):
        first_use = (USING_VADMIN / "references" / "first-use.md").read_text(encoding="utf-8")
        result = (USING_VADMIN / "references" / "implementation-guidance-result.md").read_text(encoding="utf-8")
        prompt = (USING_VADMIN / "agents" / "openai.yaml").read_text(encoding="utf-8")
        shell = (USING_VADMIN / "references" / "shell-boundaries.md").read_text(encoding="utf-8")
        skill = (USING_VADMIN / "SKILL.md").read_text(encoding="utf-8")
        for text in (first_use, result, prompt):
            self.assertNotIn("visual-language", text)
            self.assertNotIn("Visual language", text)
            self.assertNotRegex(text, r"\bant\b")
        self.assertIn("Do not add business-module CSS", shell)
        self.assertIn("Do not add business-module CSS", skill)
        self.assertIn("Aura-Only / Zero-Lumo Rule", shell)
        self.assertNotIn("visual-language", shell)

    def test_aura_zero_lumo_rule_is_explicit(self):
        shell = (USING_VADMIN / "references" / "shell-boundaries.md").read_text(encoding="utf-8")
        interactions = (USING_VADMIN / "references" / "page-interactions.md").read_text(encoding="utf-8")
        skill = (USING_VADMIN / "SKILL.md").read_text(encoding="utf-8")
        for text in (shell, interactions, skill):
            for required in (
                "--lumo-*",
                "LumoUtility",
                "ButtonVariant.LUMO_*",
                "RadioGroupVariant.LUMO_*",
                "Aura-native",
                "--vaadin-*",
            ):
                self.assertIn(required, text)

    def test_admin_views_and_standalone_embedded_routes_are_distinct(self):
        shell = (USING_VADMIN / "references" / "shell-boundaries.md").read_text(encoding="utf-8")
        anchor = (USING_VADMIN / "references" / "production-anchor.md").read_text(encoding="utf-8")
        runtime = (USING_VADMIN / "references" / "spring-boot-runtime.md").read_text(encoding="utf-8")
        skill = (USING_VADMIN / "SKILL.md").read_text(encoding="utf-8")
        for text in (shell, anchor, runtime, skill):
            self.assertIn("@Route(autoLayout = false)", text)
        for required in ("AdminModule", "no `@Route`", "No business-module CSS", "scoped", "Isolated from the admin shell's session"):
            self.assertIn(required, shell)
        for required in ("Spring Boot AOT", "`prototype`", "cookie scope", "production-anchor.md"):
            self.assertIn(required, runtime)
        self.assertIn("AdminModuleViewAnchor", anchor)
        self.assertIn("Spring Boot application class", anchor)

    def test_stateful_flow_view_session_serialization_and_sensitive_state_checklist(self):
        runtime = (USING_VADMIN / "references" / "spring-boot-runtime.md").read_text(encoding="utf-8")
        skill = (USING_VADMIN / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Stateful Flow view session serialization and sensitive-state safety", skill)
        self.assertIn("StateNode", skill)
        for required in (
            "## Stateful Flow View Session Serialization And Sensitive State",
            "`transient`",
            "deserialization",
            "reload",
            "Secondary dialogs",
            "plaintext credentials",
            "`StateNode`",
            "external session",
        ):
            self.assertIn(required, runtime)

    def test_vadmin_guardrails_do_not_leak_host_or_unreleased_framework_details(self):
        forbidden = (
            "DevCloud",
            "Element UI",
            "postMessage",
            "FlowKit",
            "flowkit-",
            "flowkit.",
            "jfoundry-idempotency",
            "IdempotencyExecutor",
            "FlowCommandIntentRegistry",
        )
        for file in USING_VADMIN.rglob("*.md"):
            text = file.read_text(encoding="utf-8")
            for term in forbidden:
                self.assertNotIn(term, text, f"unexpected {term!r} in {file}")


if __name__ == "__main__":
    unittest.main()
