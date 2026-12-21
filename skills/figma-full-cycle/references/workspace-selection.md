# Choose the Git workspace

Use the user's explicit choice for this task, then the project's documented `git_workspace_mode`, then `auto`. Keep a one-time override local to the task. Read-only work stays in place. Plan the choice during inspection and apply it only after validating the task.

| Mode | Editing location |
|---|---|
| `current` | Stay in this directory on the current branch. |
| `branch` | Use a dedicated task branch in this directory. |
| `worktree` | Use a dedicated task branch in a separate checkout. |
| `auto` | Apply the rules below. |

Identify the task by its change ID, recorded branch and project naming rules. Check local branches and **all** worktrees, including any assigned by the host. Verify that a match belongs to this task. A matching slug alone is insufficient. If the name is taken by unrelated work, ownership is unclear or an explicit mode conflicts with the existing checkout, agree on a safe location first.

**In auto mode**

1. Stay in place for initial preparation, outside Git or before the first commit. Keep Git-dependent steps pending where unavailable.
2. Resume in the verified task checkout, including an existing worktree or the current task branch. Reuse the recorded base. For an existing task branch with no checkout, use it in place when safe or in its own worktree for parallel tasks.
3. Give each independent concurrent editing task a separate worktree. For one new feature on a clean mainline, choose `branch`. Otherwise stay in place for compatible edits. Verify the intended base before starting a feature from an unrelated branch or detached HEAD.

**Safety takes priority in every mode.** Preserve staged, unstaged and untracked preparation work. If required inputs exist only here, stay here in `auto` for a single compatible task. If isolation would lose those inputs, concurrent edits would overlap, or unrelated changes could conflict, ask how to isolate the work before proceeding. Never switch at risk to local edits, force a checkout, recreate a branch, stash or transfer uncommitted files automatically.

For a new branch use the project's naming convention and verified base. Reuse existing branches by name without a creation flag. If the branch is checked out elsewhere, use that verified location when compatible. Never nest worktrees. Use an external host-approved directory for a new one. If a mode cannot be applied safely, report the reason and agree on an alternative.

Verify the actual branch, directory and required files before editing and on resume. For an in-place switch, note required file versions and permissions beforehand and compare afterward. For another checkout, compare against the original directory. Re-read changed instructions and pause work that needs missing inputs. Record the chosen mode and effective location in the task record, keeping machine-specific paths local.

During the [local Git check](../SKILL.md#local-git-check), pass `--task-branch <name>` to the bundled helper for an exact local branch lookup. Inspect both `task_branch.exists` and `task_branch.checkouts` even for an unborn branch. The checkout matches include entries beyond the display limit. This lookup cannot establish task ownership.

Keep the project preference in existing project guidance. When no preference exists, document the default in the pipeline manifest. Record the project preference, any task override, the decision source, effective mode, actual branch and base in the manifest. On resume use the saved task decision unless the user changes it. Keep paths in the local runtime file. For an older manifest verify the existing checkout and fill in missing fields without starting over.
