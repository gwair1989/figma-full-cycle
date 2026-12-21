# Adapter: Codex

Maps the core capabilities (`../SKILL.md`) onto Codex. `AGENTS.md` and the Codex instructions are binding; `CLAUDE.md` is project reference material as long as it does not contradict higher-priority instructions.

## Capability map

| Capability | Codex |
|---|---|
| Call a sub-skill | a skill from the current session's live catalog, by its exact registered name; bundled identities keep the plugin namespace when registered that way |
| Enumerate skills | use the session's available-skills catalog first, including plugins; inspect configured user/project skill directories and plugin resources only to resolve missing metadata, never assume one installation path |
| Enumerate MCP tools / servers | current tool catalog and available search facility per role keyword; configured servers are candidates only until a real call succeeds |
| Enumerate project-local tooling | `AGENTS.md`, project docs, `Makefile` / scripts in the repository |
| Check Figma MCP availability | `tool_search` for Figma tools → one `_whoami` as the auth probe → a real `_get_metadata` on the parsed parent node; record transport, identity and the actual capabilities in the ledger |
| Ask the user | a direct question in the reply; `request_user_input` only when that mechanism is available to the mode |
| Subagent explorer | collaboration role `explorer` |
| Subagent worker | `default` for analysis, or `worker` with explicit file ownership |
| Separate worktree only | Follow [workspace selection](../references/workspace-selection.md). For creation use `git worktree add` at the host's external location and attach it as directed by the host. Reuse an existing checkout without creating another. |
| Show/set build defaults | read the project's effective settings and runner selection. With XcodeBuildMCP as the selected builder, inspect `session_show_defaults` before any scoped `session_set_defaults`. When that provider owns selection, pin the verified `simulatorId` and clear the name |
| Build / test / run | [Command order](../../_figma-full-cycle-shared/references/xcode-capabilities.md#discovery) per operation. Follow explicit user instructions, project rules and suitable scripts or wrappers before MCP and direct system commands. |
| Preview rendering | independently discover Apple `RenderPreview` or another rendering route; select and verify destination/configuration per shared Xcode capabilities |
| Simulator UI input | independently discover observation/input/capture tools; XcodeBuildMCP's `snapshot_ui` uses `elementRef`, other providers follow their own schema |
| Debugging / profiling / localization | optional roles from discovery, activated only for the corresponding scoped work |
| Physical iPhone control | bundled `device-usage` via its discovered name; Device Hub through available desktop Computer Use, with device CLI diagnostics per that skill; never pass physical IDs to simulator tools |
| Figma read acquisition | `_get_metadata` once for the parent map; scoped `_get_design_context` as the primary child read; `_get_screenshot`, `_get_variable_defs`, optional `_get_code_connect_map` / `_get_motion_context` only for evidence gaps; `_download_assets` at stage 2. Find the actual server prefix with `tool_search` |
| Figma write boundary | never call `_use_figma`, `_add_code_connect_map`, `_send_code_connect_mappings`, `_upload_assets`, `_create_new_file`, `_generate_figma_design` without a separate explicit user request to modify Figma |
| Compact Strings inspection | `python3 <shared-root>/scripts/localization_context.py` (read-only `inventory/lookup/diff/validate`; root = the repo or owning scope) |
| UI Plan validation | `python3 <skill-root>/scripts/ui_plan.py validate --plan <PLAN> --manifest <MANIFEST> --project-root <REPO> --phase <ui\|production>` |
| Finalize the branch | manually: final gates → ask the user → PR / merge / leave it, by their choice |

## Role bindings (Codex names)

Roles come from `../references/capability-discovery.md`. Only the pinned identities are fixed; the rest are **candidates seen in Codex catalogs**, where namespacing differs from Claude Code. Verify each against the live session catalog, including plugin entries, and bind whatever covers the role best this run.

| Stage | Role | Candidates seen in Codex catalogs | Fallback |
|---|---|---|---|
| 1 | `feature-spec` | bundled `figma-feature-spec`, exact registered name | — |
| 1, 2, 3, 5, 8 | `design-source-read` | authenticated Figma MCP including the final pin check | no read path → blocker |
| 2 | `asset-import` | pinned `import-figma-assets` | — |
| 5–7, physical scope only | `physical-device-control` | bundled `device-usage`, exact registered name | report unavailable control; required physical UI checks stay blocked |
| 1, 3 | `design-to-code-workflow` | the official Figma design→code skill under its catalog name or namespaced alias | absent → do not fake `skillNames`; use the registered generic implementation skill (`figma-implement-design` and the like) |
| 3 | `platform-design-translator` | an official SwiftUI-specific Figma translator | generic binding + the UI skills below |
| 3, 4 | `platform-ui-idiom` | `build-ios-apps:swiftui-ui-patterns` | project documentation + precedent |
| 4 | `view-refactor` | `build-ios-apps:swiftui-view-refactor` | skip the conditional stage, record why |
| 5 | `visual-comparison` | bundled `figma-design-compare`, exact registered name | missing companion is a blocker; its internal reviewer fallback remains available |
| 6 | `adaptivity-check` | bundled `swiftui-adaptivity-check`, exact registered name | missing companion is a blocker |
| 3, 6 | `compact-layout` | bundled `swiftui-compact-layout`, exact registered name | required for compact fixes only |
| 3, 7 | `app-architecture` | a discovered skill matching the documented or user-confirmed project architecture | implement the resolved architecture contract directly; unresolved → ask the user |
| 7 | `test-authoring` | the stack's testing skill | the project's test conventions |
| 8 | `code-review` | `swift-code-reviewer` | an available `gsd-code-review`, else a manual review pass |
| 0, 2–8 | `build-run` | user-directed or project commands and wrappers | compatible Apple Xcode MCP or XcodeBuildMCP, then permitted direct CLI |

The optional Xcode roles and fallback rules live in
[capability discovery](../references/capability-discovery.md); apply
[Xcode capabilities](../../_figma-full-cycle-shared/references/xcode-capabilities.md#discovery)
to distinguish a running service from tools actually exposed in this chat. Tool names in this
adapter are examples, not a requirement to connect or configure a particular server.

Stage 3 context stays `clientLanguages=swift`, `clientFrameworks=swiftui`; pass the exact mapping label only as `codeConnectLabel` of a separate `_get_code_connect_map`.

## Parallel features

Use `collaboration.spawn_agent` only when available and authorized. Separate Codex tasks only on an explicit user request.

Use the [shared preflight checks](../references/capability-discovery.md#preflight-checks).
