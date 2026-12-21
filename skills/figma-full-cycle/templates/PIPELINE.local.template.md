# <FEATURE> — runtime state (gitignored, never in a PR)

- Original project directory: <ABS_PATH>
- Selected project directory: <ABS_PATH>
- Workspace decision: <EFFECTIVE_MODE_AND_REASON>
- Git preflight: <ROOT_BRANCH_HEAD_OR_UNBORN_AND_LOCAL_CHANGE_COUNTS>
- Local operations / conflicts / existing worktrees: <SUMMARY>
- Preparation files checked in the selected directory: <PATHS_AND_GAPS_ONLY>
- Simulator selector / runtime / actual UDID per run: <PROJECT_SELECTOR_OR_RUNNER_MANAGED> / <OS> / <UDID_WHEN_AVAILABLE>
- Physical target / device identifiers (only when requested): <LOCAL_DETAILS_OR_NONE>
- Physical app / build / control channel / input capability: <LOCAL_DETAILS_OR_NONE>
- Device evidence directory / recorder manifest: <GITIGNORED_PATHS_OR_NONE>
- Project/workspace: <PATH>
- Host macOS version / build per execution host: <VERSION_OR_UNKNOWN> / <BUILD_OR_UNKNOWN>
- Xcode version/build / developer directory: <VERSION_BUILD> / <PATH>
- Project configuration format: <pbxproj / xcproj / not-applicable>
- Build / preview / simulator UI providers: <SELECTED_BINDINGS_OR_NOT_USED>
- Preview definition / fixture / rendered destination / applied overrides / provenance: <LOCAL_DETAILS_OR_NONE>
- Scheme / configuration: <SCHEME> / <CONFIG>
- Test plan / configurations / scope: <PLAN_OR_SCHEME_DEFAULT> / <CONFIGURATIONS> / <TARGETS_OR_SUITE>
- Run manifest / result bundle / executed cases / budget and warning results: <PER_RUN_OR_NONE>
- Build / test / launch / final verification: <COMMANDS_AND_SOURCE_PER_OPERATION_WITHOUT_SECRETS>
- Isolation / limits: <RUNNER_OR_LOCKS_AND_BUDGETS>
- Reused build or test evidence: <RUN_ID_INPUTS_AND_PRODUCTS_OR_NONE>
- DerivedData: <PATH>
- Baseline build/test before changes: <result; known pre-existing failures>
- Strings owning scope: <ABS_PATH_OR_NONE>
- Strings batched query / expected path::key entries files: <GITIGNORED_PATHS_OR_NONE>
- UI Plan transient context / validator logs: <GITIGNORED_PATHS_OR_NONE>
- Figma normalized node-evidence cache: <GITIGNORED_PATH_OR_NONE>
- Figma MCP transient logs / download metadata: <GITIGNORED_PATHS_OR_NONE; NO_TEMP_URLS_IN_TRACKED_FILES>
- Local keys: names only (never write values)

## Local cycle metrics

> Never move these into the tracked manifest. Fill them from what actually happened; use `n/a` when the environment does not provide the metric.

| Stage | Started | Finished | Duration | First-pass gate | Repair loops | Visual loop-backs | Figma read calls / cache hits | Notes |
|-------|---------|----------|----------|-----------------|--------------|-------------------|-------------------------------|-------|
| | | | | `<pass\|fail\|n/a>` | `0` | `0` | `<0 / 0>` | |
