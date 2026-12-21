"""Verify scoped strict checks without reading unchanged catalog contents."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import localization_context as strings


class LocalizationScopeTests(unittest.TestCase):
    def setUp(self):
        env = patch.dict(os.environ)
        env.start()
        self.addCleanup(env.stop)
        for name in list(os.environ):
            if name.startswith("GIT_"):
                os.environ.pop(name)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / "App repository "
        self.app = self.root / "App"
        self.app.mkdir(parents=True)
        self.table = self.app / "Main.strings"
        self.table.write_text('"title" = "Old";')
        (self.app / "Unchanged.strings").write_text("malformed legacy table")
        self.git("init", "-q")
        self.git("add", ".")
        self.git("commit", "-qm", "baseline")

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
                        "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null",
                        *args], check=True, cwd=self.root, capture_output=True)

    def test_scoped_diff_and_validation_read_only_the_changed_table(self):
        self.table.write_text('"title" = "New";')
        self.git("add", "App/Main.strings")
        (self.root / "Outside.strings").write_text("invalid")
        parser = strings.build_parser()
        args = parser.parse_args(["diff", "--root", str(self.app), "--strict",
                                  "--expected-entry", "App/Main.strings::title"])
        with patch.object(strings, "git_blob", wraps=strings.git_blob) as read:
            self.assertEqual(strings.diff_command(args), 0)
            read.assert_called_once_with(self.root, "HEAD", "App/Main.strings")
        self.assertEqual(strings.changed_current_paths(self.app, "HEAD"), ({self.table}, set()))
        args.expected_entry = ["App/Other.strings::title"]
        self.assertEqual(strings.diff_command(args), 2)

    def test_expected_catalog_addition_preserves_relative_order_of_existing_keys(self):
        catalog = self.app / "Localizable.xcstrings"

        def write_keys(*keys):
            catalog.write_text(json.dumps({
                "sourceLanguage": "en", "strings": {key: {} for key in keys}, "version": "1.0",
            }))

        write_keys("a", "c")
        self.git("add", "App/Localizable.xcstrings")
        self.git("commit", "-qm", "catalog baseline")
        args = strings.build_parser().parse_args([
            "diff", "--root", str(self.app), "--strict", "--expected-entry", "App/Localizable.xcstrings::b",
        ])
        write_keys("a", "b", "c")
        self.assertEqual(strings.diff_command(args), 0)
        write_keys("c", "b", "a")
        self.assertEqual(strings.diff_command(args), 2)

    def test_untracked_and_deleted_tables_remain_visible(self):
        moved = self.table.rename(self.app / "Renamed.strings")
        self.assertEqual(strings.changed_current_paths(self.root, "HEAD"), ({moved}, {"App/Main.strings"}))


if __name__ == "__main__":
    unittest.main()
