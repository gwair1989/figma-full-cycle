# Stage 1 — Spec + UI Plan

**Read before starting** (skip what the session already holds): [`../ui-plan-contract.md`](../ui-plan-contract.md); [`../strings-workflow.md`](../../../_figma-full-cycle-shared/references/strings-workflow.md) unless the Strings row resolved `not-applicable`. The acquisition contract was read at preflight.

## Requirements destination

Before writing, follow applicable project instructions, the engineering profile when present, and the project's spec guides and configuration. Find accepted behavior and identify the active change by feature, scope and ID. Reuse that change. For a new feature use the project's documented creation procedure inside the selected checkout. Never choose a workflow solely because a tool is installed.

| Project workflow | Where to write |
| --- | --- |
| OpenSpec | Read accepted specs. Use the active change's own schema, paths and instructions for proposed requirements and scenarios. Keep design and tasks in their respective artifacts. Leave accepted specs intact until the project's promotion step. |
| Spec Kit | Follow the configured feature directory and templates. Update its feature spec, with implementation details in the associated plan and tasks. Preserve required headings and IDs. |
| Markdown or custom | Use the project's existing paths, record IDs, format and validation procedure. Reuse an existing feature spec even if no formal workflow is named. |
| Neither workflow nor existing spec | Use the bundled Markdown template at `docs/<FEATURE>_SPEC.md`. Reuse this file on subsequent runs. |

If the destination is ambiguous, inaccessible or missing a required tool, resolve the affected step before writing. Never substitute a second spec. Preserve existing edits. A legacy spec alongside an active change requires reconciliation before updates. Keep unique content and avoid automatic deletion, migration, external publication or archival.

Record the workflow, change ID if applicable, actionable requirements references and project check in the manifest's `Requirements sources` section. Keep `docs/<FEATURE>_PIPELINE.md` and `docs/<FEATURE>_UI_PLAN.json` in their usual locations. Store technical mappings and evidence there. Use `sources[].kind: spec` with an exact section or record ID in `ref` for behavior derived from requirements.

## Role binding

`feature-spec` (pinned `figma-feature-spec`) over the `design-source-read` binding, per the acquisition contract:

- Load the `design-to-code-workflow` binding before the first context call.
- For a project workflow or existing spec, request a **handoff only** from the spec skill. Merge its findings into the selected native artifacts using their required structure. Keep technical details such as the architecture note, screen map and asset inventory in the project's design artifacts or existing pipeline records. For the Markdown fallback, pass the resolved output path and include confirmed acceptance scenarios in the same document.
- Preserve accepted behavior. Record proposed changes and observable acceptance scenarios in the active spec. In `ui-first`, keep unknown behavior deferred and follow the project's draft rules. Never invent answers to satisfy a validator.
- One metadata map for the parent/large frame → scoped `get_design_context` as the primary read for the selected children.
- Reconcile any provisional [app appearance](../../../_figma-full-cycle-shared/references/project-ui-conventions.md#app-appearance) with confirmed new-app variants before mapping colors and assets. Record the mode and evidence in Colors. Keep the project policy current when in scope. Preserve an existing app's modes even when the feature has only one mock.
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
- Reference the resolved Project architecture contract and its source in the design notes or fallback spec. Missing architecture is a user question before this stage, including in `ui-first`.

## Screen states and transitions

For each new or changed screen, including changes to behavior alone, check the active requirements, project guidance and existing behavior even if the only mockup shows success. Follow the project's state review when available.

- Consider initial, loading, success, empty, error, offline and partial content, plus retry, refresh, cancel and back. Include feature-specific cases. Record only applicable cases and group exclusions with a short reason. A static About screen needs no network states.
- Map visual states to UI Plan `states` and actions to `interactions`. Keep existing IDs. Cite the actual source for each. A documented empty state without a frame can use `source: spec`. Never fabricate a Figma node or infer a product decision from a static image.
- Resolve missing behavior with the user before implementing it. In `ui-first` retain unresolved product decisions as `deferred-to-spec` and use the plan's supported unknown or TBD fields. Keep UI blockers separate.
- Use the project's existing verification record for expected outcomes and later results. Link it from **Screen state checks** in the manifest. When no project record exists, use that section directly. Keep required product decisions in the active requirements.

## Fallback

- `design-to-code-workflow` unbound → its documented fallback, without faking a declared name.
- Code Connect unavailable → project audit.
- `design-source-read` blocked → blocker.

## Gate

- Capability ledger and Figma access probe recorded.
- Figma capability / source quality / provenance recorded.
- Reopen the recorded requirements and confirm the correct change, affected sections and acceptance scenarios. Run applicable project checks for this phase and record evidence. If no validator exists, verify links and coverage directly. The UI Plan must be on disk.
- Architecture note matches the documented or user-confirmed contract.
- `ui_plan.py --phase ui` passes.
- Blockers answered.
- Every copy and mapping has provenance and status.
- Every affected screen has applicable cases, sources and open questions recorded.
