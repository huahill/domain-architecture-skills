import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from scripts import plugin_release as release
from tests.plugin.test_changelog import LOG


class ReleaseTests(unittest.TestCase):
    def test_only_a_version_increase_with_matching_notes_can_publish(self):
        self.assertIsNone(release.candidate("1.0.0", "1.0.0", LOG))
        self.assertEqual(release.candidate("0.9.0", "1.0.0", LOG), "v1.0.0")
        for base, current in [("0.9.0", "1.1.0"), ("1.1.0", "1.0.0"),
                              ("0.8.0", "1.0.0"), ("0.9.0", "1.0.0+codex.1")]:
            with self.subTest(base=base, current=current), self.assertRaises(SystemExit):
                release.candidate(base, current, LOG)

    def test_annotated_tag_is_reusable_only_for_the_same_commit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            original = Path.cwd()
            try:
                os.chdir(root)
                release.git("init", "--bare", "-q", "remote")
                release.git("init", "-q", "source")
                os.chdir("source")
                release.git("remote", "add", "origin", str(root / "remote"))
                release.git("config", "user.name", "Tester")
                release.git("config", "user.email", "test@example.org")
                release.git("commit", "-qm", "First", "--allow-empty")
                sha = release.git("rev-parse", "HEAD")
                release.ensure_tag("v1.0.0", sha)
                self.assertEqual(release.git("cat-file", "-t", "v1.0.0"), "tag")
                remote = release.git("ls-remote", "--tags", "origin")
                self.assertIn(sha + "\trefs/tags/v1.0.0^{}", remote)
                release.ensure_tag("v1.0.0", sha)
                release.git("commit", "-qm", "Second", "--allow-empty")
                with self.assertRaisesRegex(SystemExit, "conflicting"):
                    release.ensure_tag("v1.0.0", release.git("rev-parse", "HEAD"))
                self.assertEqual(release.git("ls-remote", "--tags", "origin"), remote)
            finally:
                os.chdir(original)

    @patch.object(release, "ensure_tag")
    @patch("scripts.plugin_release.subprocess.run")
    def test_recover_missing_release_then_leave_published_notes_intact(self, run, ensure):
        run.return_value = subprocess.CompletedProcess([], 1, stderr="release not found")
        release.publish("v1.0.0", "abc", "Curated notes")
        ensure.assert_called_once_with("v1.0.0", "abc")
        run.assert_called_with(["gh", "release", "create", "v1.0.0", "--verify-tag",
                                "--title", "v1.0.0", "--notes-file", "-"],
                               input="Curated notes", text=True, check=True)
        run.reset_mock()
        run.return_value = subprocess.CompletedProcess([], 0, stdout='{"tagName":"v1.0.0","isDraft":false}')
        release.publish("v1.0.0", "abc", "Different notes")
        self.assertEqual(run.call_count, 1)

    @patch.object(release, "ensure_tag")
    @patch("scripts.plugin_release.subprocess.run")
    def test_draft_or_lookup_failure_stops_publication(self, run, ensure):
        for result in [subprocess.CompletedProcess([], 0, stdout='{"tagName":"v1.0.0","isDraft":true}'),
                       subprocess.CompletedProcess([], 1, stderr="HTTP 403")]:
            run.reset_mock()
            run.return_value = result
            with self.assertRaises(SystemExit):
                release.publish("v1.0.0", "abc", "notes")
            self.assertEqual(run.call_count, 1)
