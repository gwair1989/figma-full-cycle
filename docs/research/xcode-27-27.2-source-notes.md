# Xcode 27–27.2: source notes for Figma → SwiftUI skills

Checked 2026-10-30. Research only; no skill behavior changed. Apple documentation was fetched directly, including its public DocC JSON, after the search service returned errors.

## Version evidence and limits

- Apple's [release-note index](https://developer.apple.com/documentation/xcode-release-notes) lists **27, 27.1, and 27.2**. All three release notes specify Swift 6.4 and macOS Tahoe 26.6 or later as the host requirement. SDK versions differ; do not infer that every platform has an SDK matching the Xcode minor version.
- Apple's [release feed](https://developer.apple.com/news/releases/rss/releases.rss) exposes [Xcode 27, build 27A266a, September 14](https://developer.apple.com/news/releases/?id=09142026h), [27.1, build 27A9275, October 15](https://developer.apple.com/news/releases/?id=10152026a), and [27.2 RC, build 27B48, October 19](https://developer.apple.com/news/releases/?id=10192026g). This feed snapshot does **not** establish that RC is the latest available build.
- The parent research process separately observed local `xcodebuild -version`: **Xcode 27.2, build 27B52**, selected at `/Applications/Xcode.app/Contents/Developer`. Treat this as installed-tool evidence, not proof of a public release date or channel. Release notes do not by themselves establish RC/final status.

## Verified changes and implications

| Version | Apple-documented change | Implication for these skills (recommendation) |
| --- | --- | --- |
| 27 | Preview Snapshot supports appearance, orientation, type size, widget timelines and Live Activity states; reports platform/device/OS. `RenderPreview` supports groups and reports preview name/line. Canvas adds `#Preview(arguments:)`, arbitrary iOS resizing, localization and contrast overrides; `PreviewProvider` is deprecated. | Use parameterized previews for fixture states and record render provenance. Keep canvas-only capabilities distinct from MCP parameters actually exposed by the installed tool. |
| 27 | Agents gain simulator boot/install/launch/touch/screenshot operations, debugger control, scheme/destination discovery and build-setting inspection. String Catalog tools can prepare projects and translate. | Add separately discoverable optional capabilities, then route each task through the available adapter. |
| 27 | SwiftUI Instruments adds update summaries and layout/cache-miss detail; `xctrace` supports JSON recording options and bounded-time export. New launch-test template covers orientation/localization/appearance combinations; `XCUIVoiceOverService` drives VoiceOver tests. | Optional performance/accessibility diagnostics and targeted regression coverage. |
| 27.1 | Canvas Display override previews alternative displays. | Add display selection only for relevant devices and tool support. |
| 27.2 | `RenderPreview` lists render destinations and accepts a selected destination. | Discover, explicitly select, and record the destination before comparing images. |
| 27.2 | JSON `.xcproj` configuration format, supported by Xcode 27+. | Discover both formats and check dependent project-editing tools before conversion. |

Sources: [Xcode 27 release notes](https://developer.apple.com/documentation/xcode-release-notes/xcode-27-release-notes), [27.1 release notes](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_1-release-notes), [27.2 release notes](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_2-release-notes). Relevant Apple issue IDs: 172961797, 174692209, 177076406, 182215198, 175179787, 176935844, 176376425, 162137231, 147328805, 47649405, 171320057, 168770106, 175858549, 182598534, 186442676, 184661114.

## MCP setup: keep the two documented paths distinct

Apple's [external-agent guide](https://developer.apple.com/documentation/xcode/giving-external-agents-access-to-xcode) describes enabling external tools in Intelligence settings, opening a project in Xcode, and configuring Codex with `codex mcp add xcode -- xcrun mcpbridge`.

The Xcode 27 release notes separately describe an **early-preview** workspace-independent server introduced in beta 5: `sudo xcrun mcp-server enable`, then `xcrun mcp-server status` (181836944). Its configuration may require relaunch/reboot. Do not make privileged setup or its unrestricted unattended option a default step. Discover installed capabilities before assuming the preview server supersedes the documented bridge.

Apple also supports agent plug-ins containing skills, MCP servers and ACP configurations. Its [agent customization guide](https://developer.apple.com/documentation/xcode/extending-and-customizing-agents) puts Xcode-launched Codex configuration under `~/Library/Developer/Xcode/CodingAssistant/codex`; that scope differs from a standalone Codex installation. Plug-in packaging is a future distribution opportunity, not required for the present workflow.

## Repository priorities

1. **P1 — capability discovery.** Add optional `preview-render`, `simulator-ui`, `debugger`, and `localization` adapters alongside existing build/run tooling. Use tool discovery and schema inspection, avoiding guessed names/arguments and a monolithic builder requirement.
2. **P1 — preview evidence.** Integrate destination selection, provenance, a small state/appearance/type-size/localization matrix, and `#Preview(arguments:)` guidance into adaptivity and comparison flows. Preserve LAY11's native screenshot requirement: a preview render does not establish runtime navigation or interaction correctness.
3. **P1 — project configuration compatibility.** `skills/import-figma-assets/SKILL.md:14` correctly discovers `.xcodeproj` and `.xcworkspace`; no new top-level project extension is needed. Add format-aware guidance for the internal `.pbxproj` or `.xcproj` configuration, and check builders, asset importers and project parsers before offering migration. Apple's [format guide](https://developer.apple.com/documentation/xcode/updating-your-xcode-project-configuration-file-format) says JSON becomes the default in 27.2, supports Xcode 27+, and can be reverted through source control. Existing property-list projects remain supported.
4. **P2 — localization.** Offer String Catalog MCP only when supported and authorized by the task. Preserve the read-only `localization_context.py` validation path. Preparing localization can create catalogs, add languages, and remove stale extracted keys; avoid triggering it during inspection or comparison.
5. **P2 — Device Hub refinement.** Existing `device-usage` already documents 27.1/27.2 and the inactivity fix (182695157 / FB23873443). Extend only missing version-gated capabilities: 27.2 Sidecar touch, slow animations, memory-pressure simulation and screenshot controls. The notes retain limits: iPhone Duo screenshots can initially be black, its content is unavailable to accessibility inspection in Device Hub, and text-size customization is unavailable on iOS 18 or earlier.
6. **P3 — diagnostics/tests.** Add optional `xctrace` recording options, SwiftUI layout diagnostics, launch configuration coverage and VoiceOver tests when the feature or reported problem warrants them; avoid adding a profiling/test gate to every visual comparison.

## Remaining verification

Local read-only probes by the parent research process returned `mcp-server: running`, `Permission: enabled`, and no open workspaces; this chat exposes XcodeBuildMCP, but no Apple `RenderPreview` tool. A running service therefore does not establish that its tools are connected here. Local `xctrace help record` confirms both recording-options flags; `devicectl --version` reports 651.32.

The release notes establish product capabilities, not the presence of a connector in this Codex session. Before implementing, enumerate actual MCP tools, inspect schemas, and run one representative preview for each supported route. Source notes do not prove pixel parity or replace on-device evidence. No beta-only API, project-format migration, agent configuration, simulator setting, or localization file was changed during this research.
