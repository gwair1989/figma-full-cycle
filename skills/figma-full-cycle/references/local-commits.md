# Local commits

Read the project's documented `git_commit_mode`. Use `manual` when unset. An explicit user instruction for this task takes precedence. Keep a one-time request scoped to the named changes. Record the project preference in the project's existing guidance and any task override with the change.

| Mode | When to make a local commit |
|---|---|
| `manual` (default) | Only on the user's direct request. Record stage results and continue after required checks pass. |
| `confirm` | After a verified stage with changes, show the proposed diff summary, files and commit subject. Wait for approval of that specific diff before committing. A decline or pending answer leaves the files in place and allows independent work to continue. |
| `per-stage` | Automatically commit the task's changes once per successfully verified stage. For an empty diff, record the gate result and skip the commit. |

Before any commit, check the exact candidate diff, including staged changes, against task ownership. Preserve unrelated edits and existing staging, including separate hunks in a shared file. If the intended change cannot be isolated, defer the commit and report why. Run the project’s required pre-commit checks and scan the proposed content for secrets, including new files. If a check or the scan fails, defer the commit and report the affected paths without exposing secret values. Commit only the reviewed, nonempty diff. If it changes after review, repeat the checks and obtain fresh approval in `confirm`.

Keep the check result, tested inputs and evidence in the task record so a stage can finish and resume with local edits. Record an actual commit only after Git confirms it. After interruption, verify the evidence and inspect local history before retrying an authorized commit. A pending or failed commit is a separate outcome from the stage checks. Push, PR creation and merge each require user authorization.

## Resume a pipeline

Read the full manifest and verify the actual task checkout, current project policy, tested inputs and gate evidence. Reconcile local history and working files with the same feature, stage, base and diff. A subject or an unchanged HEAD alone cannot establish which changes were verified. Mark affected evidence stale and repeat the affected checks when inputs differ.

For older manifests without a mode, apply the project policy or the default. Treat prefilled subjects and `ready_to_commit` rows as proposals. If a matching commit already landed, record its actual subject once. If none landed and the gate is current, complete the stage and handle the pending commit under the effective mode. In `confirm`, reuse approval only for the exact reviewed diff. In `per-stage`, retry only if the stage diff can still be isolated. Keep a failed or deferred commit visible in the stage note until resolved. Never create a catch-up commit merely because a subject is missing.

Record the outcome and gate evidence before moving on. For an authorized stage commit use the project's naming convention or `pipeline(<FEATURE>): stage N — <name>`. When only recording a commit's own metadata, keep the update for the next authorized change or handoff. A bookkeeping update alone need not trigger a further stage commit.
