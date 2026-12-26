import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"


class MarketplaceManifestTests(unittest.TestCase):
    def test_release_versions_agree(self):
        codex = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
        claude = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        marketplace = json.loads(
            (ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8")
        )
        base, separator, cachebuster = codex["version"].partition("+codex.")
        self.assertTrue(separator)
        self.assertRegex(cachebuster, r"^\d{14}$")
        self.assertEqual(claude["version"], base)
        self.assertEqual(marketplace["metadata"]["version"], base)
        self.assertEqual(marketplace["plugins"][0]["version"], base)

    def test_codex_plugin_category_is_developer_tools(self):
        plugin = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["interface"]["category"], "Developer Tools")

    def test_codex_marketplace_uses_local_root_plugin_source(self):
        data = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
        self.assertEqual(data["name"], "huahill")
        self.assertEqual(len(data["plugins"]), 1)
        plugin = data["plugins"][0]
        self.assertEqual(plugin["name"], "domain-architecture")
        self.assertEqual(plugin["source"], {"source": "local", "path": "./"})
        self.assertEqual(plugin["category"], "Developer Tools")

    def test_readmes_require_marketplace_before_plugin_add(self):
        for name in ("README.md", "README_ZH.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn("codex plugin marketplace add huahill/domain-architecture-skills", text)
            self.assertIn("codex plugin add domain-architecture@huahill", text)
            self.assertIn("codex plugin list --marketplace huahill", text)
            self.assertNotRegex(text, r"`0\.\d+\.\d+`")
            self.assertLess(
                text.index("codex plugin marketplace add huahill/domain-architecture-skills"),
                text.index("codex plugin add domain-architecture@huahill"),
            )

    def test_all_shipped_skills_are_documented_and_have_no_broken_reference_links(self):
        skills = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir())
        self.assertEqual(
            skills,
            [
                "domain-architecture-guidance",
                "domain-architecture-workflow",
                "domain-modeling",
                "using-flowkit",
                "using-jfoundry",
            ],
        )
        for doc_name in ("README.md", "README_ZH.md", "AGENTS.md"):
            text = (ROOT / doc_name).read_text(encoding="utf-8")
            for skill in skills:
                self.assertIn(skill, text, f"{skill} missing from {doc_name}")
            self.assertNotIn("using-vadmin", text, f"stale using-vadmin in {doc_name}")

        ref_pattern = re.compile(r"(?:(?P<other>[a-z0-9-]+)/)?(?P<rel>references/[A-Za-z0-9_.-]+\.md)")
        for skill in skills:
            skill_dir = ROOT / "skills" / skill
            skill_md = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn(f"name: {skill}", skill_md)
            for match in ref_pattern.finditer(skill_md):
                target_dir = (ROOT / "skills" / match.group("other")) if match.group("other") else skill_dir
                rel = match.group("rel")
                self.assertTrue((target_dir / rel).is_file(), f"broken link {match.group(0)} in {skill}/SKILL.md")
            self.assertNotIn("using-vadmin", skill_md)


if __name__ == "__main__":
    unittest.main()
