# Xcode 27.3+ capabilities and evidence

## Discovery

Require Xcode **27.3 or later** wherever Xcode work runs, including CI. Reuse current project version evidence or run `python3 <shared-root>/scripts/xcode_version.py` in the selected environment. This [read-only probe](../scripts/xcode_version.py) checks the CLI version and build selected by `xcrun`. Record the effective developer directory locally, accounting for `DEVELOPER_DIR`. Verify a different runner, MCP host or CI selection separately. On an older or unknown version, report the affected check, continue independent work and leave selection and permissions unchanged. Preserve the app's deployment target, Swift language mode and supported runtimes.

**macOS 27.3+ is recommended.** Earlier supported hosts can still run the checks. Record the host macOS version and build alongside Xcode in local run evidence. Reuse the `macos` field from a current `prepare-ios-project` probe on the same host when available. Fill missing values with `sw_vers -productVersion` and `sw_vers -buildVersion` on the machine running the tool. Record `unknown` for unavailable values. Never infer the host OS from the SDK or simulator runtime.

Choose a route separately for build, test, launch, capture and final verification, in order.

1. Explicit user instructions for the operation.
2. Applicable project instructions, engineering profile and documentation. Check the scheme and actual CI plan.
3. Existing project scripts, Make targets or wrappers covering the operation.
4. A verified MCP capability, such as Apple Xcode MCP or XcodeBuildMCP.
5. Permitted direct commands such as `xcodebuild` or `swift test`.

Keep the workspace/project, scheme, configuration, destination, runtime, plan, scope, budgets, locks and worker limits. Respect runner-managed selection and isolation. Record the actual destination locally. Distinguish runtime IDs and compatible device types even when OS versions match. Never pass a physical destination to a simulator command. For a required `~/.local/bin/ios-build`, check its help, run from the project with the actual `--workspace` or `--project`, `--scheme`, configuration and applicable simulator/OS. Use `--test`, compact output and `--get-errors <result-id>` for failures. Use the project's own command for unsupported workflows such as a named plan. A missing mandatory route blocks its check. Diagnose a failed gate from its results without switching providers to bypass it.

Reuse a successful test build for a compatible build check when sources, resources, dependencies, settings, toolchain, destination and required products match. Prefer launching an existing product for runtime evidence. A build alone cannot prove test execution. Preserve fresh builds, mandatory final checks and CI.

Bind only needed roles. Verify the active checkout, scheme and destination with read-only queries. Separate build, preview, simulator control, localization and diagnostics. Use the live schema and exact registered names. An adapter's connection, service status or another client's configuration cannot establish workspace access. Distinguish an IDE bridge from a server-managed workspace. Never enable services or grant permissions during discovery. Missing optional capabilities leave other routes usable.

## Preview evidence

1. Use deterministic project fixtures and the required [LAY-11 previews](../../swiftui-adaptive-layout/references/layout-rules.md#lay-11--prove-adaptivity-do-not-claim-it). Group existing fixture states with `#Preview(arguments:)` when editing is in scope. Rendering can build or run preview code. Use an allowed route with isolated data. Supplied images and inspection alone require no preview edits.
2. With Apple `RenderPreview`, inspect `supportedOverrides` for this preview, scheme and destination. Choose the preview definition by file/index and the fixture by `canvasControls.groupItems` index. Match the result's `displayName` and `sourceLineNumber` when available. A group item index selects a fixture within a definition.
3. Use a returned `renderDestinations` identifier in `preferredRenderDestination`. Select only listed `localizations`, `previewVariants` and controls. Read `previewVariantGroups` before setting `previewVariantOverrides`. Include the required parent for a child and use a list for a multi-select group. Rediscover options after context changes. Never guess variant spellings or infer parameters from Canvas menus.
4. Verify `renderedDestination` separately from the workspace selection. Compare requested settings with applied overrides in the returned artifact metadata and filename where available. A list of supported choices or a submitted request alone proves no setting. Inspect the saved image at its actual pixel dimensions. Reject stale, downscaled, blank, wrong-state or error images. Use another verified route or leave ambiguous required rows open.
5. Save compact provenance per row. Include revision and dirty inputs, file, preview, fixture, provider, Xcode build, actual platform, model, OS, dimensions, appearance, orientation, type size, locale, relevant display/posture, applied overrides and time. Keep full responses, identifiers and paths local. Refresh affected rows after changes, including assets and fixtures.

A verified preview can support design comparison. Resized Canvas and alternative displays help explore layouts. LAY-11 still requires native runtime captures. Verify navigation, input, appearance switching and state retention across display changes in the running app.

## Project configuration

Discover `.xcodeproj` and `.xcworkspace`. Inside a project, identify property-list `.pbxproj` or JSON `.xcproj`. Follow the authoritative project generator when present. Verify editor support before changing membership, settings or resources. Never feed JSON to a property-list parser, create parallel configs or convert to accommodate a tool. An assigned catalog may need only content edits. Check synchronized folders for unintended resource membership, including generated documents. Inspect the scoped diff and build the affected target. For a requested migration check team and CI compatibility first.

## Tests and execution evidence

- If using Apple MCP, check the active scheme and plan with `XcodeListTestPlans`. Legacy schemes may use test targets without plans. Confirm duplicate names by path. Check enabled tests with `GetTestList` for the same scheme and plan, using the full result when truncated. Keep the runner's actual plan authoritative.
- In UI test targets Xcode 27.3 supports Swift Testing with XCUIAutomation. Follow existing XCTest or Swift Testing conventions and assertions. Preserve plan interoperability and crash settings. For approved iPhone Duo routes, check API/runtime availability before using `XCUIHinge`. Verify the visible result and retained state. Use VoiceOver automation only under the enabled policy.
- Inspect the actual command exit, result bundle, runner manifest and required configuration coverage. Confirm cases ran for the required targets, selectors and routes. Missing, skipped or failed required cases stay open. Distinguish logical tests from repetitions and parameterized runs. Preserve enforcement of budgets and source warnings. Apple `GetCodeCoverage` reads the latest workspace result. Match its bundle path to the tested run before using it. Line coverage cannot prove a route ran.

Map existing commands by behavior. Preserve the project's approval requirements and route list. For example, a prepared project may offer host `test-core`, focused simulator `test`, unit-level `quick` and full `verify`. Run cheap checks first when independent. Use focused levels while implementing and the required final gate on final inputs. Never introduce these command names, add UI routes, change budgets or install a test regime during a feature. Keep visual inspection and hardware checks separate from ordinary test commands.

## Diagnostics and targeted tests

Use only for a relevant issue or explicit requirement. Reuse matching traces and run records. Keep traces local and compare the same device, scenario and time window.

- For a missing simulator runtime, inspect selected Xcode and runtime availability. Xcode 27.3 validates runtime integrity. Report discovery or access errors without changing system permissions. If a runtime remount interrupts a run, verify the destination and restart the affected check under project rules.
- For a hang, use `xcrun xctrace triage --input <trace> --limit 5 --format markdown` on a trace containing Hangs and Time Profiler. Select the process/run when ambiguous. For async cancellation inspect the intended session's LLDB `language swift task tree` if supported.
- For layout regressions use the SwiftUI instrument on supported OS versions (iOS 26+). The old View Body and View Properties instruments are gone. Inspect long updates and cache misses. Discover tracks and detail names from the trace. Use `xcrun xctrace show <trace> --track <track> --object-graph <name>` to find node IDs, then narrow with `--seed <id> --depth 2 --format json`. Check local help before recording. Inspect `--show-recording-options` for the chosen template, including memory instruments when relevant.
- Reuse launch tests with `runsForEachTargetApplicationUIConfiguration` for supported combinations. Record actual coverage, including any gaps in fixture or text-size cases.

## Sources

Apple [27.3 release notes](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_3-release-notes), [XCUIAutomation](https://developer.apple.com/documentation/xcuiautomation), [project formats](https://developer.apple.com/documentation/xcode/updating-your-xcode-project-configuration-file-format) and [external agents](https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode).
