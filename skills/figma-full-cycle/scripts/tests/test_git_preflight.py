"""Exercise read-only inspection in disposable local repositories."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CLI = Path(__file__).resolve().parents[1] / "git_preflight.py"


class PreflightTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve() / "App with spaces "
        self.root.mkdir()
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_ALLOW_PROTOCOL="",
                        GIT_TERMINAL_PROMPT="0", GIT_EDITOR="true")

    def git(self, *args, success=True):
        proc = subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.org",
                               "-c", "core.hooksPath=/dev/null", *args],
                              capture_output=True, cwd=self.root, env=self.env)
        self.assertEqual(proc.returncode == 0, success, proc.stderr)
        return os.fsdecode(proc.stdout).rstrip("\n")

    def snapshot(self):
        return {p.relative_to(self.root): (p.read_bytes(), p.stat().st_mtime_ns)
                for p in self.root.rglob("*") if p.is_file()}

    def check(self, *args, folder=None, code=0, env=None):
        before = self.snapshot()
        proc = subprocess.run([sys.executable, str(CLI), str(folder or self.root), *args],
                              capture_output=True, env=env or self.env, text=True)
        self.assertEqual(proc.returncode, code, proc.stderr + proc.stdout)
        self.assertEqual(self.snapshot(), before)
        return json.loads(proc.stdout)

    def init(self):
        self.git("init", "-q", "-b", "main")

    def base(self):
        self.init()
        (self.root / "AGENTS.md").write_text("base\n")
        self.git("add", "AGENTS.md")
        self.git("commit", "-qm", "base")

    def test_no_git_no_repo_and_invalid_metadata(self):
        self.assertEqual(self.check()["state"], "not_repository")
        self.assertEqual(self.check(code=2, env=dict(self.env, PATH=""))["state"], "git_unavailable")
        (self.root / ".git").write_text("bad metadata")
        self.assertEqual(self.check(code=2)["state"], "unknown")

    def test_unborn_staged_unstaged_and_untracked(self):
        self.init()
        name = "файл\nс пробелом"
        (self.root / name).write_text("original")
        self.git("add", name)
        (self.root / name).write_text("change")
        for number in range(3):
            (self.root / str(number)).touch()
        report = self.check("--limit", "1")
        self.assertTrue(report["dirty"])
        self.assertEqual((report["branch"], report["head_state"], report["head"]), ("main", "unborn", None))
        self.assertEqual(report["staged"]["paths"], [name])
        self.assertEqual(report["unstaged"]["paths"], [name])
        self.assertEqual(report["untracked"]["count"], 3)
        self.assertEqual(len(report["untracked"]["paths"]), 1)

    def test_clean_and_missing_preparation_in_linked_checkout(self):
        self.base()
        head = self.git("rev-parse", "HEAD")
        clean = self.check()
        self.assertFalse(clean["dirty"])
        self.assertEqual(clean["head"], head)
        other = self.root.parent / "other checkout"
        self.git("worktree", "add", "-q", "--detach", str(other), "HEAD")
        (self.root / "AGENTS.md").write_text("updated")
        (self.root / "verify").write_text("local")
        args = ("--check", "AGENTS.md", "--check", "verify", "--compare-with", str(self.root))
        report = self.check(*args, folder=other, code=1)
        self.assertEqual(report["head_state"], "detached")
        self.assertEqual(report["worktree_count"], 2)
        self.assertEqual({r["path"] for r in report["worktrees"]}, {str(self.root), str(other)})
        self.assertFalse(report["files"]["AGENTS.md"]["match"])
        self.assertEqual(report["files"]["verify"]["current"], "missing")
        (other / "AGENTS.md").write_text("updated")
        (other / "verify").write_text("local")
        self.assertTrue(self.check(*args, folder=other)["files"]["verify"]["match"])

    def test_task_branch_lookup_is_exact_and_independent_of_limit(self):
        self.base()
        name = "tasks/ios-7"
        self.git("branch", name + "0")
        self.git("tag", name)
        def lookup():
            return self.check("--task-branch", name, "--limit", "1")["task_branch"]

        self.assertEqual(lookup(), {"name": name, "exists": False, "checkouts": []})
        self.git("branch", name)
        self.assertEqual(lookup(), {"name": name, "exists": True, "checkouts": []})
        other = self.root.parent / "task checkout"
        self.git("worktree", "add", "-q", str(other), name)
        self.assertEqual([t["path"] for t in lookup()["checkouts"]], [str(other)])
        here = self.check("--task-branch", "main")["task_branch"]
        self.assertEqual(here["checkouts"][0]["path"], str(self.root))

    def test_invalid_task_branch_and_unborn_checkout(self):
        self.init()
        for name in ("tasks/../main", "HEAD", "-bad", "a b"):
            self.assertEqual(self.check("--task-branch=" + name, code=2)["state"], "unknown")
        unborn = self.check("--task-branch", "main")["task_branch"]
        self.assertFalse(unborn["exists"])
        self.assertEqual(unborn["checkouts"][0]["path"], str(self.root))

    def test_merge_conflict_and_resolved_but_unfinished_merge(self):
        self.conflict("merge")
        self.git("add", "AGENTS.md")
        info = self.check(code=1)
        self.assertEqual(info["conflicts"]["count"], 0)
        self.assertIn("merge", info["operations"])

    def test_rebase_conflict(self):
        self.conflict("rebase")

    def conflict(self, operation):
        self.base()
        self.git("checkout", "-qb", "other")
        (self.root / "AGENTS.md").write_text("theirs")
        self.git("commit", "-qam", "theirs")
        self.git("checkout", "-q", "main")
        (self.root / "AGENTS.md").write_text("ours")
        self.git("commit", "-qam", "ours")
        self.git(operation, "other", success=False)
        report = self.check(code=1)
        self.assertIn(operation, report["operations"])
        self.assertEqual(report["conflicts"]["paths"], ["AGENTS.md"])

    def test_outside_file_and_executable_bit(self):
        self.base()
        original = self.root.parent / "original"
        original.mkdir()
        (original / "tool").write_text("same")
        (original / "tool").chmod(0o755)
        (self.root / "tool").write_text("same")
        (self.root / "outside").symlink_to(original / "tool")
        report = self.check("--check", "outside", "--check", "tool", "--compare-with", str(original), code=1)
        self.assertEqual(report["files"]["outside"]["current"], "external")
        self.assertFalse(report["files"]["tool"]["match"])
        self.assertEqual(self.check("--check", "../tool", code=2)["state"], "unknown")


if __name__ == "__main__":
    unittest.main()
