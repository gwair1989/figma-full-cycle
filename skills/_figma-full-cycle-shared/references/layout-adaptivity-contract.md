# Layout & Adaptivity — Pipeline Integration

Layout rules live in the independently usable
[SwiftUI Adaptive Layout skill](../../swiftui-adaptive-layout/SKILL.md), with one canonical
[rules reference](../../swiftui-adaptive-layout/references/layout-rules.md). This file only maps
that skill to pipeline and visual-validation bookkeeping; it contains no second copy of the rules.

Resolve the exact registered skill name, including a plugin namespace. Load it before stage 3
and retain its rules for stages 5, 6 and 8. Specification work reads the relevant rule when needed.
The preflight audit uses the compact Layout baseline in
[project-ui-conventions.md](project-ui-conventions.md); read the full rules early only when that
row cannot otherwise be resolved.

Record project sources, reference canvas when applicable, permitted scaling API, supported
devices/orientations and forbidden patterns in the manifest's Layout row. Use the usual
`matched / project-specific / skill-fallback / inferred-from-code / conflict / not-applicable`
statuses. Standalone visual checks follow [validation-context.md](validation-context.md) and put
these decisions in their report. The layout skill itself needs neither a manifest nor a report file.

## Single-flow pagers

Apply [Single-flow pagers](../../swiftui-adaptive-layout/references/layout-rules.md#single-flow-pagers).
Populate the spec/UI Plan with page order, shared/changing regions, inputs and animation before
implementation. Mark policy-derived interactions `source: spec`, with the spec section in
`sources`; use `user` or `figma-prototype` only when those actually supply the behavior.

## Stage integration

| Stage | Obligation |
|-------|------------|
| Preflight | Resolve the Layout row and the bundled `adaptive-layout` role |
| 1 | Describe layout through containers/relations; map pager frames to one screen's page states |
| 3 | Enforce LAY-01…LAY-13 and working pager inputs/content animation, including in `ui-first` |
| 5 | Compare at a non-reference size; apply LAY-07 tolerance and relational edge checks |
| 6 | Capture and review the LAY-11 device/configuration matrix |
| 8 | Recheck changed layout against the canonical rules and rerun applicable detections |

## Pipeline helpers

The full cycle retains the shared [ui_guard.py](../scripts/ui_guard.py) gate. It detects
LAY-01…LAY-04, LAY-08…LAY-10, LAY-12 and LAY-13; pass `--reference-canvas` when known. Its
`constants` command exposes resolved sizes. Unresolved values and the reported reviewer-only
rules still require inspection. A `// ui-guard: allow LAY-04 — <reason>` waiver is reported and
reviewed under the caller's waiver policy, never hidden.

Visual validators use [screenshot_diff.py](../scripts/screenshot_diff.py) only with a real mock
and `sips`. Without them, inspect every native capture. Mechanical results do not prove clipping
across device classes, detailed visual fidelity or pager motion; the canonical rules define the
manual coverage. A standalone install of `swiftui-adaptive-layout` does not require these helpers.
