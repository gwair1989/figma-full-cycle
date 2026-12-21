"""Toolchain selection and optional catalog compilation."""
import contextlib
import io
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import localization_context
import xcode_version


def response(version="27.3", code=0):
    return subprocess.CompletedProcess([], code, f"Xcode {version}\nBuild version 27C47\n", "")


def validate(argv):
    args = localization_context.build_parser().parse_args(argv)
    return args.handler(args)


class XcodeTests(unittest.TestCase):
    @patch("subprocess.run")
    def test_numeric_minimum_and_future_versions(self, run):
        for version in ("27.3", "27.3.1", "27.10", "28"):
            run.return_value = response(version)
            self.assertIn(version, xcode_version.check_xcode())
        for version in ("27.2.99", "26.9", "27", "unknown", "27.3.0.2"):
            run.return_value = response(version)
            with self.assertRaises(RuntimeError):
                xcode_version.check_xcode()

    @patch("subprocess.run")
    def test_unverified(self, run):
        run.side_effect = [FileNotFoundError(), subprocess.TimeoutExpired("xcrun", 20),
                           response(code=1), subprocess.CompletedProcess([], 0, "Xcode 27.3\n", "")]
        for _ in range(4):
            with self.assertRaises(RuntimeError):
                xcode_version.check_xcode()

    @patch("subprocess.run")
    def test_catalogs_probe_once_and_compile_only_when_supported(self, run):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            args = ["validate", "--root", tmp]
            self.assertEqual(validate(args + ["--xcode"]), 0)
            for name in ("One", "Two"):
                (Path(tmp) / (name + ".xcstrings")).write_text(
                    '{"sourceLanguage":"en","strings":{},"version":"1.0"}')
            self.assertEqual(validate(args), 0)
            run.assert_not_called()
            run.return_value = response("27.2")
            self.assertEqual(validate(args + ["--xcode"]), 1)
            self.assertEqual(run.call_count, 1)
            run.reset_mock()
            run.return_value = response()
            self.assertEqual(validate(args + ["--xcode"]), 0)
            self.assertEqual([call.args[0][1] for call in run.call_args_list],
                             ["xcodebuild", "xcstringstool", "xcstringstool"])
            for call in run.call_args_list[1:]:
                self.assertIn("--dry-run", call.args[0])


if __name__ == "__main__":
    unittest.main()
