# Xcode capabilities and evidence

Read **Discovery** when choosing Xcode tooling, **Preview evidence** before live preview capture,
and the remaining sections only for project edits or requested diagnostics. These are optional
routes, not a minimum Xcode version or a requirement to install another MCP server.

## Discovery

Record the selected Xcode version/build and developer directory; use the current tool catalog
and schemas to distinguish Apple Xcode MCP, XcodeBuildMCP, and project CLI capabilities. Bind
build/test, preview rendering, simulator interaction, debugging and localization independently.
A provider that builds successfully does not necessarily render previews or control a device.
Keep exact tool names and one selected provider/toolset per role in the ledger or standalone report.

- Probe project/scheme/destination access through available read-only operations. Record the
  project in the current worktree and actual target/runtime; do not select another open checkout.
- A listed tool is a candidate, not yet a successful probe. A running `mcp-server` service does
  not mean its tools are exposed to this agent. Never call an Apple tool through an assumed
  XcodeBuildMCP alias, or copy parameters between their schemas.
- The documented `mcpbridge` route uses an open Xcode project and external-tool access. Xcode 27
  release notes also describe an early-preview `mcp-server` route without an open workspace.
  Check the installed route instead of treating either behavior as universal. Setup/configuration
  changes belong to an authorized setup task; normal discovery does not enable services, change
  agent configuration or grant unrestricted permissions.
- Xcode-launched Codex has its own configuration scope; standalone Codex configuration does not
  prove the same tools are connected inside Xcode, or vice versa.
- No Apple MCP: retain XcodeBuildMCP or project CLI for build/test/run, and available Canvas,
  simulator or device capture for visual work. Missing optional tooling is not a pipeline blocker.
  A required check with no working route stays uncovered; alternate tooling must prove the same
  requirement before closing it.

## Preview evidence

1. Identify source file, preview and fixture state. Where the project toolchain supports it,
   `#Preview(arguments:)` can group loading/empty/content/error fixtures without duplicating the
   view. Use the project's state/dependency mechanism and deterministic fixtures; do not trigger
   production side effects or invent states. Keep the smallest/largest previews required by
   [LAY-11](../../swiftui-adaptive-layout/references/layout-rules.md#lay-11--prove-adaptivity-do-not-claim-it).
2. Inspect the rendering tool's actual schema. Xcode 27 supports grouped previews and appearance,
   orientation and type-size variants; widget timeline/Live Activity options apply only to those
   targets. Canvas localization/resizing/contrast options do not establish matching MCP arguments.
   Use only exposed overrides; a missing override needs another route or an uncovered row.
3. With Xcode 27.2's `RenderPreview` destination support, discover available destinations and
   explicitly select the intended one using the tool's returned identifier. On another provider
   or older version, verify the effective destination from output or the actual Canvas selection.
   Never relabel an automatic/default destination as the requested device.
4. Save the rendered bytes and compact provenance per row: source revision/dirty state, file,
   preview name/line (when returned), fixture/state, tool/provider, Xcode build, actual platform,
   device/runtime, dimensions, effective appearance/orientation/type size/locale and capture time.
   Record display/container size when relevant. Unverified required configuration stays open.
   Keep identifiers, full responses and absolute machine paths in local artifacts/runtime state.
5. Open the saved image before judging it. A placeholder, stale render or error image is not UI
   evidence. Resolve a missing runtime or failed render through its actual diagnostic; do not
   silently substitute another platform. Rerender affected rows after code, fixtures, resources,
   toolchain or configuration changes; preserve previous results as historical evidence.

Xcode 27's resizable Canvas helps explore intermediate widths; 27.1 adds an alternative-display
override. Use them only within the project's supported configurations. A container render does
not establish a physical device's safe areas or display-switching behavior. Preview evidence can
serve design comparison; LAY-11 still requires native simulator/device captures for adaptivity,
and runtime navigation/input checks require an actual app run. Standalone inspection does not
authorize adding or rewriting previews.

## Project configuration

Discover `.xcodeproj` bundles and `.xcworkspace` as before. Inside a project bundle, inspect
whether configuration uses the property-list `.pbxproj` or JSON `.xcproj` format. The latter is
the default for new projects in Xcode 27.2 and is supported by Xcode 27+; it is not a replacement
extension for the outer bundle.

Before changing target membership, resources or settings, verify that the chosen project editor
supports the existing format. Do not run a `.pbxproj`-only parser over JSON, create a parallel
configuration file, or migrate the project to accommodate an editor. Use a compatible editor or
Xcode operation, inspect the scoped diff and build the affected target. Asset content edits in an
already assigned catalog may need no project-file change. A requested migration is separate:
check team/CI tooling compatibility, use Xcode's conversion and validate the resulting build.

## Diagnostics and targeted tests

Activate only for a reported problem, project requirement or requested investigation; these are
not new gates for every visual comparison. Discover the debugger/profiler capability when needed.

- For async hangs/cancellation, Xcode 27's LLDB `language swift task tree` can reveal task
  relationships. Verify local debugger help and capture the relevant stack/task evidence before
  changing concurrency code. Debugger MCP operations must target the intended app/session.
- For SwiftUI update/layout regressions, use Instruments' Summary of Updates and layout/cache-miss
  details to test a concrete hypothesis. Discover JSON options without recording on supported versions:

  ```sh
  xcrun xctrace record --template 'Time Profiler' --show-recording-options
  ```

  Check local help/templates, then use `--recording-options <file>` for a bounded recording of
  the selected target/scenario. Keep traces local and record duration/configuration; comparisons
  need the same scenario and target. Unsupported flags fall back to installed profiling tooling.
- For recurring launch/layout regressions, Xcode 27's launch-test template opts into
  `runsForEachTargetApplicationUIConfiguration`. Use supported orientation/localization/appearance
  combinations and record which actually ran. It does not cover every fixture or Dynamic Type row.
- `XCUIVoiceOverService` can drive focus, spoken output and navigation tests when the active
  Accessibility contract calls for them. Verify platform availability; tool discovery alone does
  not activate accessibility changes or tests.

## Sources

- [Xcode 27](https://developer.apple.com/documentation/xcode-release-notes/xcode-27-release-notes),
  [27.1](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_1-release-notes),
  [27.2](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_2-release-notes).
- [External agents](https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode)
  and [agent configuration](https://developer.apple.com/documentation/xcode/extending-and-customizing-agents).
- [Project configuration formats](https://developer.apple.com/documentation/xcode/updating-your-xcode-project-configuration-file-format).
