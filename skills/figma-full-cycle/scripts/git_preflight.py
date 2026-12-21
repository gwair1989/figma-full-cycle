#!/usr/bin/env python3
"""Inspect a checkout without changing branches, refreshing the index or contacting a remote."""
import argparse
import filecmp
import json
import os
from pathlib import Path
import shutil
import subprocess


def git(root, *args):
    env = dict(os.environ, LC_ALL="C", GIT_OPTIONAL_LOCKS="0", GIT_NO_LAZY_FETCH="1",
               GIT_ALLOW_PROTOCOL="", GIT_TERMINAL_PROMPT="0")
    # A hook's environment must not redirect inspection to another checkout or index.
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR",
                 "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE"):
        env.pop(name, None)
    return subprocess.run(["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
                           "-c", "core.untrackedCache=false", *args], cwd=root, env=env,
                          capture_output=True, timeout=20)


def checked(root, *args):
    result = git(root, *args)
    if result.returncode:
        raise ValueError(os.fsdecode(result.stderr)[:500] or "Git inspection failed")
    return os.fsdecode(result.stdout)


def changes(raw, limit):
    groups = {k: {"count": 0, "paths": []}
              for k in ("staged", "unstaged", "untracked", "conflicts")}

    def add(group, path):
        entry = groups[group]
        entry["count"] += 1
        if len(entry["paths"]) < limit:
            entry["paths"].append(path)

    branch = oid = None
    for row in raw.split("\0"):
        if row.startswith("# branch.head "):
            branch = row[len("# branch.head "):]
        elif row.startswith("# branch.oid "):
            oid = row[len("# branch.oid "):]
        elif row.startswith("1 "):
            fields = row.split(" ", 8)
            if fields[1][0] != ".":
                add("staged", fields[8])
            if fields[1][1] != ".":
                add("unstaged", fields[8])
        elif row.startswith("u "):
            add("conflicts", row.split(" ", 10)[10])
        elif row.startswith("? "):
            add("untracked", row[2:])
        elif row and not row.startswith("# "):
            raise ValueError("Unsupported Git status entry")
    if not oid or not branch:
        raise ValueError("Missing branch metadata")
    return {"branch": None if branch == "(detached)" else branch,
            "head": None if oid == "(initial)" else oid,
            "head_state": "unborn" if oid == "(initial)" else "detached" if branch == "(detached)" else "attached",
            "dirty": any(x["count"] for x in groups.values()), **groups}


def worktrees(raw):
    result = []
    for block in raw.split("\0\0"):
        if not block:
            continue
        tree = {}
        for field in block.split("\0"):
            name, _, value = field.partition(" ")
            if name == "worktree":
                tree["path"] = value
            elif name == "branch":
                tree["branch"] = value.removeprefix("refs/heads/")
            elif name == "HEAD":
                tree["head"] = value if value.strip("0") else None
            elif name in ("locked", "prunable", "detached", "bare"):
                tree[name] = True
        if "path" not in tree:
            raise ValueError("Invalid Git worktree record")
        result.append(tree)
    return result


def availability(base, relative):
    path = base / relative
    if not path.exists():
        return "missing"
    if not path.resolve().is_relative_to(base):
        return "external"
    if not path.is_file() or not os.access(path, os.R_OK):
        return "unreadable"
    return "executable" if os.access(path, os.X_OK) else "readable"


def task_branch_info(repo, name, trees):
    ref = "refs/heads/" + name
    if name.startswith("-") or name == "HEAD" or git(repo, "check-ref-format", ref).returncode:
        raise ValueError("Invalid local task branch name")
    result = git(repo, "show-ref", "--verify", "--quiet", ref)
    if result.returncode not in (0, 1):
        raise ValueError("Could not check local task branch")
    return {"name": name, "exists": result.returncode == 0,
            "checkouts": [tree for tree in trees if tree.get("branch") == name]}


def inspect(root, paths=(), compare_with=None, limit=30, task_branch=None):
    root = Path(root).resolve()
    report = {"directory": str(root), "state": "unknown"}
    try:
        if not root.is_dir():
            raise ValueError("Missing inspection directory")
        if compare_with:
            compare_with = Path(compare_with).resolve()
            if not paths or not compare_with.is_dir():
                raise ValueError("--compare-with requires an existing directory and --check files")
        report["files"] = {}
        for name in dict.fromkeys(paths):
            relative = Path(name)
            if relative.is_absolute() or ".." in relative.parts or not relative.parts:
                raise ValueError("--check needs a relative file path inside the selected directory")
            state = availability(root, relative)
            item = {"current": state}
            if compare_with:
                prior = availability(compare_with, relative)
                item["original"] = prior
                item["match"] = (prior == state and state in ("readable", "executable")
                                 and filecmp.cmp(root / relative, compare_with / relative, shallow=False))
            report["files"][name] = item
        if not shutil.which("git"):
            report["state"] = "git_unavailable"
            return report
        top = git(root, "rev-parse", "--show-toplevel")
        if top.returncode:
            if b"not a git repository" in top.stderr and not any(
                    os.path.lexists(p / ".git") for p in (root, *root.parents)):
                report["state"] = "not_repository"
                return report
            raise ValueError(os.fsdecode(top.stderr)[:500])
        repo = Path(os.fsdecode(top.stdout).removesuffix("\n"))
        git_dir = Path(checked(repo, "rev-parse", "--absolute-git-dir").removesuffix("\n"))
        markers = (("MERGE_HEAD", "merge"), ("rebase-merge", "rebase"),
                   ("rebase-apply", "am" if (git_dir / "rebase-apply/applying").exists() else "rebase"),
                   ("CHERRY_PICK_HEAD", "cherry-pick"), ("REVERT_HEAD", "revert"))
        report["operations"] = [label for marker, label in markers if (git_dir / marker).exists()]
        report["root"] = str(repo)
        report.update(changes(checked(repo, "status", "--porcelain=v2", "-z", "--branch",
                                      "--no-ahead-behind", "--no-renames", "--untracked-files=all",
                                      "--ignore-submodules=none"), limit))
        trees = worktrees(checked(repo, "worktree", "list", "--porcelain", "-z"))
        if task_branch is not None:
            report["task_branch"] = task_branch_info(repo, task_branch, trees)
        report.update(state="repository", worktrees=trees[:limit], worktree_count=len(trees))
    except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as exc:
        report.update(state="unknown", error=str(exc))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--check", action="append", default=[], help="Required file relative to directory")
    parser.add_argument("--compare-with", type=Path, help="Original project directory for --check comparisons")
    parser.add_argument("--task-branch", help="Check an exact local branch name and all its checkouts")
    parser.add_argument("--limit", type=int, default=30, help="Maximum paths per group and worktrees shown")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    report = inspect(args.directory, args.check, args.compare_with, args.limit, args.task_branch)
    print(json.dumps(report, indent=2))
    if report["state"] in ("unknown", "git_unavailable"):
        return 2
    if any(item["current"] not in ("readable", "executable") or not item.get("match", True)
           for item in report["files"].values()):
        return 1
    return int(bool(report.get("operations") or report.get("conflicts", {}).get("count")))


if __name__ == "__main__":
    raise SystemExit(main())
