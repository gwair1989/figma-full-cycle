---
name: swiftui-adaptivity-check
description: 'Use when checking existing SwiftUI screens across device sizes, safe areas, appearances, text sizes, locales, orientations or keyboard states, or when screen content is wrapped in a vertical ScrollView without ForEach, List or an equivalent list structure. Works without Figma, standalone or as stage 6 of figma-full-cycle. Triggers: "check adaptivity", "check the screen on a small iPhone", "check the layout across devices". Not for Figma visual fidelity or implementing business logic.'
---

# SwiftUI Adaptivity Check

Validate existing UI against its supported device/configuration matrix. Owns the adaptivity
workflow and completion criteria used independently and by `figma-full-cycle` stage 6.

## Inputs and setup

- Required: project/screens or native captures, with supported configuration boundaries.
- Optional: selected states, device/configuration overrides, design references, output path,
  permission to fix findings, pipeline context.
- Default report: `docs/<RUN>_ADAPTIVITY.md`.

Read [validation-context.md](../_figma-full-cycle-shared/references/validation-context.md) first:
it defines modes, audit, discovery, physical checks, fix scope and reports. `<shared-root>` is the
sibling `_figma-full-cycle-shared`. Standalone use needs no manifest, UI Plan, Figma URL,
Figma credential or mock screenshot.

Load the bundled [SwiftUI Adaptive Layout skill](../swiftui-adaptive-layout/SKILL.md) by its
exact registered name in review mode. Apply LAY-11/12/13 from its canonical
[layout rules](../swiftui-adaptive-layout/references/layout-rules.md). LAY-11 owns
device bounds, Preview/evidence requirements, edge-invariant tolerance and minimum manual coverage.
Reuse supplied constraints or derive them from project docs, the brief and relevant views.
Unknown support boundaries are a coverage question; one reference device cannot represent the app.

## Workflow

1. Build/label the required matrix from deployment target, screen states and resolved Layout,
   Typography, Colors, Strings and Accessibility constraints. Alongside LAY-11 devices include both system appearances,
   supported content sizes, documented locales/directions and long copy, supported orientations,
   keyboard and safe-area cases. VoiceOver, Reduce Motion and increased contrast require an active
   Accessibility requirement.
   If Dynamic Type is off, use the bounded fixed-size check in the [Accessibility contract](../_figma-full-cycle-shared/references/project-ui-conventions.md) within scope. For supported iPhone Duo scenarios record display and posture. Check required transitions and retained state in the running app. Use [approved UI routes](../_figma-full-cycle-shared/references/xcode-capabilities.md#tests-and-execution-evidence) when available.
   Follow the [app appearance policy](../_figma-full-cycle-shared/references/project-ui-conventions.md#app-appearance).
   Record system setting, expected app appearance and observed app appearance separately.
   In the full cycle, switch the system theme with the affected screen open. Fixed modes must stay
   fixed and `system` must follow the change, subject to documented exceptions. A forced preview
   cannot prove this transition. Inspect actual foregrounds and backgrounds for text, icons, fields,
   placeholders, pickers, toggles, lists, navigation and tab bars, sheets and alerts where present.
   Reopen presented content and check it again. A mismatch or unreadable control fails the row.
   When source is available, review vertical `ScrollView` wrappers around screen content that
   has no list structure. Inspect extracted child views as well. A list structure can use
   `ForEach`, `List`, or an equivalent custom arrangement of repeated item rows. For a wrapper
   without such a structure, resolve scroll intent from the project requirements, brief or design.
   Record unresolved intent as a coverage gap. When the screen is intended to fit without scrolling,
   apply [Vertical overflow](../swiftui-adaptive-layout/references/layout-rules.md#vertical-overflow).
   Treat a wrapper added solely to accommodate overflow as a finding in that case.
2. Bring screens up directly and capture every required row. Keep geometry-bearing screens'
   smallest/largest Previews required by LAY-11; adding them needs existing fix authorization,
   otherwise report missing required Previews as a finding. Supplied captures cover only their
   documented rows. A minimal available device supplies partial evidence and never closes
   unavailable required configurations.
   Use shared [Preview evidence](../_figma-full-cycle-shared/references/xcode-capabilities.md#preview-evidence)
   for grouped fixtures, destination selection and supported overrides. Resizable Canvas and
   alternative-display previews can explore supported configurations, but do not replace LAY-11's
   native captures or prove runtime display transitions. Unsupported required overrides need a
   different capture route or an open row, not a default-device substitute.
3. Choose evidence **per row**:
   - **Actual design/mock matching the app appearance available:** use recorded provenance/pin and run the shared helper when
     `sips` is available. Only rows with real references enter the batch plan:

     ```bash
     python3 <shared-root>/scripts/screenshot_diff.py batch \
       --plan <artifact-root>/reports/matrix.json --project-root <project-root> \
       --out <artifact-root>/reports/matrix-result.json
     ```

     Items are `{label, render, mock, ignore_top, ignore_bottom}`. Record actual markers/JSON.
     Follow shared Figma acquisition only when fetching Figma evidence; local design captures
     need no Figma call.
   - **No matching design/mock, or no `sips`:** mark geometry `not-run` with its reason. Inspect **every
     row** against native bounds/project invariants. Do not fabricate a design from another render,
     stretch a reference-device capture into a mock, or emit a mechanical clean marker.
     Direct review is a complete supported validation path.
4. Apply LAY-11 manual coverage to mechanically checked rows. Its cross-aspect clipping limits
   remain binding; inspect truncation/reflow, overlap and control placement. Verify intended edge
   relations on smallest/largest targets and the system-owned root shape, including oversized
   decoration, under shared rules. For screens intended to fit without scrolling, verify that
   all required content and controls are visible together on the smallest supported device.
   For a confirmed non-scrolling overflow, return the affected state, measurements and
   evidence to the pipeline for its compact layout handoff. Standalone, when fixes are
   authorized and `swiftui-compact-layout` is available, use it for that case and recheck
   affected rows. Otherwise follow the linked vertical overflow rule within existing scope.
5. For pending translations use sanctioned pseudolocales/fixtures or retain pending coverage/an
   approved waiver under project policy. Do not manufacture translations. Track source-layout
   success separately from translation readiness.
6. Write the shared report with the full required matrix, including unexecuted rows, measured
   edge distances, reviewed evidence and fixes/rechecks. Authorized UI changes invalidate affected
   comparison/adaptivity/physical results; return these rows to the orchestrator in pipeline mode.
   Return report path, result and coverage gaps.

## Completion criteria

- Every required row has reviewed evidence: UI fits, no unintended letterboxing, clipping or
  overlap, and background reaches system-provided edges. Rows intended to fit without scrolling
  meet the linked vertical overflow rule.
- LAY-11 edge-invariant, Preview and manual-review requirements are met; unavailable required
  configurations stay open rather than being replaced by an available device.
- Mechanical rows contain actual markers/JSON; no-reference/no-helper rows name the fallback
  and have direct review for every row.
- Translation readiness is explicit and required physical checks meet the shared contract.
- A passing result has no required row `failed`, `blocked`, `not-run` or `stale`. A skipped
  mechanical pass can coexist with a passed row after its required direct review.
