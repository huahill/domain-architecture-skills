from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]


class AbsorbedPracticeTests(unittest.TestCase):
    def test_blocking_question_round_is_the_coordinator_contract(self):
        workflow = (
            ROOT / "skills/domain-architecture-workflow/references/workflow-results.md"
        ).read_text(encoding="utf-8")
        skill = (ROOT / "skills/domain-architecture-workflow/SKILL.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("## Blocking Question Round", workflow)
        self.assertIn(
            'Word the question so "yes" accepts that recommendation.',
            workflow,
        )
        self.assertIn("A recommendation is not an accepted assumption", workflow)
        self.assertIn("Blocking Question Round", skill)
        self.assertNotIn("ask the smallest blocking question", skill)

    def test_term_sharpening_stays_in_the_modeling_result(self):
        modeling = (
            ROOT / "skills/domain-modeling/references/modeling-output.md"
        ).read_text(encoding="utf-8")
        skill = (ROOT / "skills/domain-modeling/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("## Term Sharpening", modeling)
        self.assertIn("canonical term", modeling)
        self.assertIn("one concrete scenario", modeling)
        self.assertIn("`proposed`", modeling)
        self.assertIn("root `GLOSSARY.md`", modeling)
        self.assertIn("Term Sharpening", skill)

    def test_durable_architecture_decisions_stay_in_the_architecture_file(self):
        architecture = (
            ROOT
            / "skills/domain-architecture-guidance/references/architecture-result.md"
        ).read_text(encoding="utf-8")
        skill = (ROOT / "skills/domain-architecture-guidance/SKILL.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("## Durable Decision Gate", architecture)
        self.assertIn("hard to reverse", architecture)
        self.assertIn("surprised", architecture)
        self.assertIn("real alternative was rejected", architecture)
        self.assertIn("03-architecture-guidance.md", architecture)
        self.assertIn("`docs/adr/`", architecture)
        self.assertIn("Durable Decision Gate", skill)


if __name__ == "__main__":
    unittest.main()
