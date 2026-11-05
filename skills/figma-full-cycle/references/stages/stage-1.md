# Stage 1 — Spec + UI Plan

**Read before starting** (skip what the session already holds): [`../ui-plan-contract.md`](../ui-plan-contract.md); [`../strings-workflow.md`](../../../_figma-full-cycle-shared/references/strings-workflow.md) unless the Strings row resolved `not-applicable`. The acquisition contract was read at preflight.

## Role binding

`feature-spec` (pinned `figma-feature-spec`) over the `design-source-read` binding, per the acquisition contract:

- Load the `design-to-code-workflow` binding before the first context call.
- One metadata map for the parent/large frame → scoped `get_design_context` as the primary read for the selected children.
- Separate screenshot / variable defs / Code Connect only for evidence gaps.
- For screens with editable text, carry the spec's
  [keyboard dismissal](../../../swiftui-adaptive-layout/references/layout-rules.md#keyboard-dismissal)
  decision into the UI Plan with spec provenance. Include any needed dismissal label in the copy inventory.
- Reconcile copy from Figma against the resolved Strings contract; build one deduplicated feature copy inventory and run one batched lookup.
- Fill the compact UI Plan from the spec and the project contract. Describe layout as containers and relations, never as artboard coordinates — absolute positions from design context do not enter the plan as a layout technique.
- For established pushes from a tab root, carry the spec's
  [tab bar visibility](../../../swiftui-adaptive-layout/references/layout-rules.md#tab-bar-visibility-on-push-and-pop)
  into the affected screens' layout with spec provenance.
- Apply the [single-flow pager contract](../../../_figma-full-cycle-shared/references/layout-adaptivity-contract.md#single-flow-pagers)
  when the spec identifies paging; map its frames to one screen's page states and record defaults
  with `source: spec`. Beyond the documented layout defaults, behavior absent from the
  requirements/prototype remains a question or TBD (in `ui-first`, `deferred-to-spec`); static
  mockups are not behavior evidence.
- Fill the spec's Architecture note from the resolved Project architecture contract, including its source. Missing architecture is a user question before this stage, including in `ui-first`.

## Fallback

- `design-to-code-workflow` unbound → its documented fallback, without faking a declared name.
- Code Connect unavailable → project audit.
- `design-source-read` blocked → blocker.

## Gate

- Capability ledger and Figma access probe recorded.
- Figma capability / source quality / provenance recorded.
- Spec and UI Plan on disk.
- Architecture note matches the documented or user-confirmed contract.
- `ui_plan.py --phase ui` passes.
- Blockers answered.
- Every copy and mapping has provenance and status.
