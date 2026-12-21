# Visual validation context and reports

Shared setup and evidence contract for `figma-design-compare` and `swiftui-adaptivity-check`.
`<shared-root>` is the sibling `_figma-full-cycle-shared` directory. It is installed once,
has no `SKILL.md`, and is not an invocable skill.

## Invocation modes

- **Standalone:** accept the project root, selected screens/states or supplied native captures,
  and requested configurations/output path. No pipeline manifest, UI Plan, feature branch,
  commit or completed earlier stage is required. Write the report in the user's language. Keep
  captures, comparison JSON and logs under `docs/.cache/<RUN>/` or the user's artifact directory;
  identifiers and private data stay local.
- **Pipeline:** reuse the caller's project/UI contracts, screen mapping, Figma pin when applicable,
  artifact root and relevant manifest sections. Consume the UI Plan when provided. Return report
  path, gate result, findings, evidence and affected rows. The orchestrator alone updates its
  manifest, chooses loop-backs and commits; reading a manifest does not authorize writing it.

In shared references, record-in-**manifest** requirements use the standalone report when no
pipeline is active. Stage scheduling and UI Plan bookkeeping apply only to pipeline calls.
Standalone checks derive constraints and relational invariants from project docs, the brief and
relevant views; missing evidence stays an explicit question or gap.

## Setup and scope

1. Read project instructions. Reuse current supplied contracts; otherwise resolve affected areas
   through [project-ui-conventions.md](project-ui-conventions.md), recording sources. Inspection
   does not select/change architecture. Before authorized fixes needing an architecture decision,
   use project documentation or an existing user decision; resolve absent/conflicting choices.
2. Discover available build/run, preview, capture and optional visual-review tools, or reuse caller
   bindings. Use exact registered names including namespaces. Reinvoking the owning skill is not
   a visual-review fallback.
   For live Xcode capture read **Discovery** and, when using previews, **Preview evidence** in
   [Xcode capabilities](xcode-capabilities.md). Discover preview rendering independently of the
   builder; missing Apple MCP does not block another working capture route. Supplied captures
   require provenance review, not discovery or setup of an unused tool.
3. Existing native screenshots need no rebuild. Record build/source, device, configuration and
   freshness. Supplied captures cover only recorded rows. For live capture follow the
   [command order](xcode-capabilities.md#discovery) and reuse the caller's matching build or test
   product. Verify the scheme, destination and runtime. Serialize needed builds under project limits.
   Missing access blocks affected rows only.
4. Use Figma only for required/optional design evidence, following
   [figma-mcp-acquisition.md](figma-mcp-acquisition.md). No-design adaptivity performs no Figma
   discovery/authentication and needs no token or mock.
5. Respect the saved physical policy independently of visual regression. Stay off the phone in `simulator-only`. For `on-demand` hardware cases and `required` routes, verify scope and permission first. A project requirement grants no access. Discover bundled `device-usage` by its
   registered name and follow it: Device Hub primary, iPhone Mirroring fallback unless the user
   chose otherwise. Missing control leaves required physical rows blocked; simulator results do
   not close them. Native app captures support geometry; window captures are control evidence.
   One phone covers only its own matrix rows.

Default to inspection/reporting. Fix only within authorization from the user or pipeline call,
then rerun affected captures/checks. Follow project UI contracts and preserve Accessibility scope;
add it only on an explicit requirement. Unresolved findings do not widen the change. Standalone
validation does not create branches, commits, PRs or Figma mutations.

## Project visual regression

Read the project's documented mode and command before authorized UI changes. If the project has no regression process, the pipeline still works independently. A standalone design audit creates no baseline or extra obligation. Project regression settings do not disable required design or adaptivity checks.

- Follow `off`, `on-demand` (requested or risky UI changes) or `strict` (all affected existing screens) when configured. Use the project's equivalent rules where named differently. Include indirect consumers of changed controls, styles and resources. Use the existing project command for before/after checks. A Figma mock cannot stand in for an earlier app build. Distinguish project and shared helpers even when both are named `screenshot_diff.py`. Resolve their paths, plan formats and flags separately.
- Before editing, use a matching approved app reference or capture the original app in the selected cases. Preserve the actual build and local inputs. Keep temporary artifacts in ignored storage. Never overwrite or approve a reference automatically. If the earlier build cannot be verified, record the gap. A new screen without a prior version still needs design and adaptivity review.
- Share a current native PNG by path only for the same build, capture method, screen, state, fixture, device, OS, orientation, display and posture when applicable, pixel size, locale, text size and system/app appearance. Record those details with each capture. Keep previews and running-app captures distinct. Reproduce the original scroll position and overlays. Document any narrow masks for volatile system content. Keep unmasked originals available for review.
- Run the project comparison at native resolution and the design comparison against its pinned mock separately. Record both results and artifact references. Inspect differences, typography, clipping, icons and appearance. A project regression check requires no new Figma read. A required unresolved comparison keeps its gate open. After repairs retain the original reference and refresh affected app captures.

## Report contract

Write one Markdown report with:

- Scope/mode, project/build, checked-at time, requested screens/states/configurations and sources.
- Resolved constraints/deviations; a Figma pin only when design evidence is used.
- One row per screen/state/configuration: target; native capture source, dimensions, display/posture if applicable and path;
  mechanical command/result/JSON path or explicit `not-run` reason; reviewed evidence, findings,
  required measurements and final status.
- For preview rows, include verified destination/runtime, preview file/name/state, effective
  overrides, provider/Xcode build and freshness per [Preview evidence](xcode-capabilities.md#preview-evidence).
  Distinguish preview renders from running-app captures; unavailable required overrides leave
  the affected row open, even when the default preview renders successfully.
- Findings, authorized fixes/rechecks, pending translations, blockers and uncovered scope.

Row statuses: `passed / failed / blocked / not-run / stale`. A saved image becomes evidence only
after its bytes have been opened and inspected. Preserve initial/repeated results after fixes;
changed UI/copy/build inputs invalidate affected rows until recaptured and rechecked.

Overall `passed` requires every required row to meet the owning skill's completion criteria.
Otherwise report `failed` or `blocked` with missing coverage. An audit can finish with failed
validation. Record actual helper markers; skipped geometry never gets a fabricated clean marker.

Raw payloads, screenshots and full logs stay in the artifact directory. Return compact results
and paths, not catalogs or tool responses. Per-screen review may use independent agents when
available; the current agent can perform the same documented visual review itself.
