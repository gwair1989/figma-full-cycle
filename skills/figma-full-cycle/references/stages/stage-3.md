# Stage 3 — UI implementation + architecture skeleton

**Read before starting** (skip what the session already holds): load the bundled
[`swiftui-adaptive-layout`](../../../swiftui-adaptive-layout/SKILL.md) through its exact registered
name and read its rules in full. Read the [pipeline layout integration](../../../_figma-full-cycle-shared/references/layout-adaptivity-contract.md)
and [Colors contract](../../../_figma-full-cycle-shared/references/colors-contract.md).
This stage enforces the canonical layout rules and COL-01…COL-09.

## Role binding

Consume the validated UI Plan and resolved Project architecture contract.

- A bound `design-to-code-workflow` is a mandatory workflow prerequisite before `get_design_context`; a bound `platform-design-translator` complements it, never replaces it.
- Target: `clientLanguages=swift`, `clientFrameworks=swiftui`. Declare a name in `skillNames` only when that exact registered name was discovered **and** loaded (resource prefix per the acquisition contract).
- Then `platform-ui-idiom` + `app-architecture`: create the state owners, UI bindings and interaction interfaces required by the resolved architecture. Use its navigation and dependency boundaries; business logic and external side effects wait for stage 7. Local view state follows that architecture rather than a universal prohibition.
- MCP and skill output is an intermediate structure; the UI Plan, spec and project contract define scope and behavior and forbid inferred navigation, data or persistence.

Per area:

- **Strings** — implement in one batch and run one documented extraction/generation/project-build cycle plus a key-level `diff`/`validate`.
- **Typography** — only through the project's resolved contract.
- **Accessibility** — only on an explicit requirement.
- **Colors** — the resolved Colors contract and rules COL-01…COL-09: the view references a semantic token, never a palette entry or an inline literal in any form, and a value with no token is a question, not an improvisation.
- **Layout** — the resolved Layout contract and rules LAY-01…LAY-13: native flexible layout, no fixed reference canvas/global scale, no static offset layout, no screen-sized rounded mask, and no overflow artwork sizing the root stack, however the design-to-code output arrives.
  For a requested compact variant or confirmed overflow on a screen intended to fit without
  scrolling, use [the compact layout handoff](stage-6.md#compact-layout-handoff) now.
  Preserve stage 3 gates and supply resulting captures to stages 5 and 6.
- **Text entry** — implement the planned
  [keyboard dismissal](../../../swiftui-adaptive-layout/references/layout-rules.md#keyboard-dismissal)
  here, including in `ui-first`.
- **Tab bar** — apply the planned
  [visibility during push and pop](../../../swiftui-adaptive-layout/references/layout-rules.md#tab-bar-visibility-on-push-and-pop)
  to the existing navigation flow, including in `ui-first`.
- **Paging** — follow the [single-flow pager contract](../../../_figma-full-cycle-shared/references/layout-adaptivity-contract.md#single-flow-pagers).
  Implement its UI inputs and animated page changes here, including in `ui-first`; only business
  effects and routes outside the pager wait for stage 7.

For supported toolchains, use [Preview evidence](../../../_figma-full-cycle-shared/references/xcode-capabilities.md#preview-evidence)
to group deterministic fixture states and verify selected render destinations. Preview providers
are independent of the builder; keep LAY-11's required smallest/largest source previews. Before
editing target membership/settings, follow the same reference's **Project configuration** section.
For an observed performance or async failure, use its optional **Diagnostics and targeted tests**
path; successful preview rendering does not replace the build gate.

## Fallback

- `design-to-code-workflow` unbound → do not fake `skillNames`, use its documented fallback.
- `platform-design-translator` unbound → the generic binding plus the project's UI skills and precedent.
- No matching `app-architecture` skill → implement the resolved contract directly. Unresolved architecture → ask the user before implementation; do not adopt a different pattern from another skill.

## Gate

- UI Plan hash and evidence current.
- Architecture contract resolved; UI state ownership and bindings comply with it.
- Component and token targets verified in the project.
- Expected Strings keys verified.
- Build succeeds.
- Every screen and state is `done`.
- For each pager, source inspection and a runtime walkthrough confirm the recorded page states,
  inputs and animation, synchronized indicator and stationary shared elements. Record actions and
  observed results; a still screenshot or clean UI guard run does not prove paging behavior.
- Record the applicable runtime checks for keyboard dismissal and tab bar transitions from the
  [layout verification rules](../../../swiftui-adaptive-layout/references/layout-rules.md#3-verification).
- No resolved UI convention bypassed.
- LAY-01…LAY-13 and COL-01…COL-05 detections run over the feature's changed files — or the project's own color guard with its documented invocation — and come back clean or waived in the manifest:

  ```bash
  python3 <shared-root>/scripts/ui_guard.py check --project-root . --changed-since <BASE_SHA> --reference-canvas <W>x<H> --asset-catalog <path/to/Assets.xcassets>
  ```

  The mechanical half only. Record the command, its `UI_GUARD_CLEAN` / `UI_GUARD_DIRTY` marker and the coverage note as gate evidence, and check the rules the run lists as `reviewer` by hand — a clean run is exactly as wide as that note.
