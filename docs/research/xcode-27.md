# Xcode 27.3+ for Figma Full Cycle

Reviewed 2026-12-21 against Apple's release notes, the installed toolchain, the Apple MCP schemas exposed to Codex and the local `prepare-ios-project` package. This note replaces the earlier 27–27.2 investigation. The [operating instructions](../../skills/_figma-full-cycle-shared/references/xcode-capabilities.md) ship with the skills.

## What changed

| Apple source | Relevant change | Decision |
| --- | --- | --- |
| [Xcode 27](https://developer.apple.com/documentation/xcode-release-notes/xcode-27-release-notes) | Grouped preview fixtures, appearance and type-size variants, simulator interaction, debugger and catalog tools | Choose each capability independently. Use deterministic fixtures to cover visible states. Keep the app run for interaction. |
| [27.1](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_1-release-notes) and [27.2](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_2-release-notes) | Alternative displays in Canvas, selectable render destinations and [JSON project configuration](https://developer.apple.com/documentation/xcode/updating-your-xcode-project-configuration-file-format) | Preserve the existing project format and authoritative generator. Use the actual render destination, even when the build destination is different. |
| [27.3, Previews](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_3-release-notes) | Child and multi-select variants, applied overrides in snapshot metadata and names, fixes for resolution and asset refresh | Reconcile fixture, effective settings, pixel size and changed resources before reusing a capture. The interactive delay addition concerns macOS previews. |
| [27.3, Testing](https://developer.apple.com/documentation/xcuiautomation) | Swift Testing can drive XCUIAutomation. [XCUIHinge](https://developer.apple.com/documentation/xcuiautomation/xcuihinge) enables hinge changes on supported Duo targets. | Identify UI tests by target and route. Preserve XCTest suites. Match display and posture for static comparisons and test state retention separately. |
| [27.3, Localization](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_3-release-notes) | String Catalog editing by agents, metadata changes and Swift symbol lookup | Resolve exact table/key ownership first. Keep narrow reads separate from build-and-sync operations. Retain the strict expected-entry check because host-dependent ordering changes can still affect a diff. |
| [27.3, Device Hub and Simulator](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_3-release-notes) | Option-drag, app and URL drops, runtime integrity checks and possible shutdown on remount | Verify input capability and permissions per route. Keep device access separate from project preparation. Diagnose runtime selection before retrying. |
| [27.3, Instruments](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_3-release-notes) | Hang triage, object graphs, filtered reports and configurable memory recordings. Retired View Body and View Properties instruments. | Investigate concrete failures with bounded trace queries. Keep profiling outside routine visual checks. |
| [27.3, distribution and plug-ins](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_3-release-notes) | Last Xcode release with `.xip` support. Plug-in hooks may fail in paths with spaces. | Leave archive installation to CI setup. For hook failures check the installed path and actual host configuration. Preserve support for spaces in project paths. |

The 27.3 release notes specify macOS Tahoe 26.6 or newer. Swift and SDK versions are separate from deployment settings. The 27.3 minimum applies to Xcode operations. It leaves Markdown review, supplied screenshots and host-independent checks available. Check the actual execution host after an environment change. [External agents](https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode) and [Xcode-launched agents](https://developer.apple.com/documentation/xcode/extending-and-customizing-agents) can expose different tools and configuration.

## How the skills work together

`prepare-ios-project` establishes project instructions and commands. Its nested `prepare-ios-tests` diagnoses slow runs or installs a test regime on request. The [feature pipeline](../../skills/figma-full-cycle/SKILL.md) consumes the resulting checkout. Neither preparation skill needs to be installed on the feature agent or CI.

| Prepared project modules | Pipeline handoff | Failure to prevent |
| --- | --- | --- |
| Discovery, documents, maintenance, Git workflow | Stage 0 and resume follow AGENTS through the engineering profile. Recheck uncommitted preparation inputs, architecture, workspace and commit decisions. | An isolated checkout can share HEAD but lack a local configuration or verification script. |
| Workflows, OpenSpec, Spec Kit, change template | Stage 1 updates the active proposal and acceptance scenarios. The manifest links to project evidence. The UI Plan holds implementation mappings. | A parallel feature spec can drift from the accepted change. A technical pass cannot approve or archive it. |
| UI conventions, accessibility, fixed text, screen checks | Stages 1/3/5/6/7 reuse screen IDs. Check the actual appearance transition, bounded fixed text when scaling is off, draft retention and supported display transitions. | UI-test identifiers do not enable VoiceOver. A model test cannot verify a visible error or keyboard behavior. |
| UI guard, localization | Stages 3/8 use the actual feature base for the guard and recorded Strings base for expected entries. Inspect findings, coverage and warnings. | A report-only exit of zero or comparing a clean checkout to HEAD can hide a defect. |
| Visual regression, physical iPhone | Secure required app references before changing UI. Compare app-to-app and Figma-to-app separately. Apply physical policy and permission per route. | A Figma mock cannot supply the previous app build. A required phone check can remain blocked despite a simulator pass. |
| Build commands, iOS harness, verification, CI | Keep the runner's selected scheme, destination, locks and budgets. Check the actual plan and executed cases. Preserve the project's final gate and pending cloud requirements. | A local pass, preview or line coverage from a different result cannot establish required CI coverage. |
| `prepare-ios-tests` levels, test rules, package boundaries, audit, problem log | Stage 7 reuses existing host, app and UI targets. Stage 8 verifies final inputs. Use the existing change's problem log and registry when configured. | Avoid automatic target creation, added routes, weaker warning enforcement, duplicate full runs and new reporting systems. |

### Similar filenames with different contracts

Resolve the executable path and inspect its help. Preserve project scripts in place.

| Helper | Prepared project | Shared Figma resources |
| --- | --- | --- |
| `ui_guard.py` | May filter by source directory and report findings without failing | Fallback uses `--project-root` and returns 1 for active findings. Review uncovered rules. |
| `localization_context.py` | Project `preflight` checks ownership, language and placement under its policy | Use `diff --strict` and `validate --xcode` for missing feature evidence. Reuse the same repo-relative `path::key` plan. |
| `screenshot_diff.py` | Before/after captures at matching native size with an explicit regression mode | `compare` or `batch` against a pinned mock. Shared captures require matched conditions. Keep separate verdicts. |

## Documentation cost

The entry point fell from 6,252 to 1,714 whitespace-delimited words. Stage 0 and resume now have separate procedures. Codex and Claude Code share a single preflight checklist, and stages 3 and 8 share one fallback guard command. Markdown across the full-cycle folder, including templates and both adapters, fell from 23,284 to 18,677 words. The comparison uses the working tree before this review, including pending edits. Word counts measure document size. Actual context use depends on the task and client.

## Verification and limits

- Local CLI reported Xcode 27.3 (27C47), iOS Simulator SDK 27.3, Apple Swift 6.4.4 and devicectl 699.4. Checked `xctrace help triage`, `xctrace help show`, catalog compilation and wrapper options. The local wrapper exposes a suite selector and lacks a named test-plan option.
- The live Apple MCP schema exposed render destinations, preview variant groups, localizations, group controls, test plans, coverage and catalog metadata. The schema separates supported options from the actual destination. Treat applied override metadata as artifact-dependent.
- In an isolated Git fixture both Git probes agreed. Both localization checks accepted the same new manual catalog key. Xcode compiled it in dry-run mode. Strict comparison rejected the same key assigned to an unexpected path.
- On a new untracked Swift file the project guard found LAY-04 while the old fallback scanned zero files. After the correction both detected the fault and cleared it after repair. Tests also cover ignored files, a non-ASCII path, missing comparison refs and unavailable palette coverage.
- A simulated schema-16 resume after UI-first exposed a repeated pause and missing stage-8 design-source binding. Resume now reconciles the current schema and mode before repeating visual checks.
- No live Figma session, production app build, preview render, hardware walkthrough, trace recording or cloud CI run was used. For a real rollout, validate one changed shared component on an approved project, including the actual preview artifact, native transitions and final result bundle. Add a machine-readable preview importer only after capturing representative outputs from the supported providers.
