# Stage 6 — Adaptivity

## Role binding

`adaptivity-check` is bundled
[swiftui-adaptivity-check](../../../swiftui-adaptivity-check/SKILL.md), resolved by its exact
registered name including any plugin namespace. The companion owns matrix construction,
shared-rule references, evidence paths, fallbacks and completion criteria.

## Pipeline handoff

- Supply spec/UI Plan screen-state mapping and edge invariants, deployment target, resolved UI
  contracts, artifact root, capture/build bindings and current Adaptivity matrix.
- On a repeat pass, identify [affected cases](../rechecking-results.md) including shared consumers. Repeat only rows needing new evidence and retain applicable reviewed rows in the complete matrix.
- With Dynamic Type off, include the bounded fixed-text check from the Accessibility baseline for new text. Reuse applicable evidence. Run adaptation checks only for the corresponding enabled features.
- Reuse pinned design evidence when available; direct review without a mock is supported.
  Supply requested Physical device checks separately; a phone covers only its own rows.
- Request in-scope fixes under existing feature authorization. Only the orchestrator writes its
  manifest, invalidates dependent comparison/physical rows and applies the selected local commit mode.
- Import the full required matrix, report, reviewed evidence, measurements, actual mechanical
  markers or fallback reasons, and translation readiness.

## Compact layout handoff

For a requested compact variant or a confirmed non-scrolling overflow, resolve
`compact-layout` to bundled [swiftui-compact-layout](../../../swiftui-compact-layout/SKILL.md)
by its exact registered name. Add the binding on resume if absent. Pass the affected state,
safe-area and design constraints, evidence paths, prior decisions and existing fix scope.
Keep report-only work read-only. Skip this handoff for intentional scrolling or a passing fit.

Have one owner perform the fix. The validator returns the failing cases to the orchestrator
and does not start a second fix. If the companion is unavailable or a required decision is
open, keep the affected fix pending. Reconcile approved changes with the UI Plan and build
evidence. Recheck affected cases for each changed consumer,
including reference comparison, adaptivity and any requested physical checks. Resume the
existing matrix with fresh evidence. The compact result cannot close the matrix by itself.

## Gate

The companion's completion criteria must pass for every required row. Record its report and gate
evidence; required failed, blocked, unexecuted or stale rows keep the stage open. Missing companion
is a capability blocker. Pause after success only if the current mode is still `ui-first`. Continue to stage 7 in `full` mode, including after repeat checks.
