# Recheck affected results

Use this procedure after edits or a repair loop, on resume and before finalization. The orchestrator updates the manifest. Reuse the project's existing verification record by reference when present. Otherwise use **Gate evidence** and the corresponding screen, comparison, adaptivity and device rows. Keep the earlier command, result and artifact available.

## Identify the impact

1. Compare each result with its own tested inputs. Use the recorded input digest or run evidence for uncommitted changes. When a stage commit exists, verify its scope in Git. Include later commits, local staged and unstaged edits, deletions, renames and relevant new files. Account for dirty inputs at the time of the check using the recorded digest or run evidence. Confirm the original evidence is available and matches the required scope, device, configuration and design version.
2. Use the UI Plan, feature copy inventory, component and token mappings, project references and actual callers. Trace shared dependencies through wrappers, styles and navigation to all consumers. Check for new consumers and changes outside the immediate diff. If the mapping is incomplete, widen to the affected flow, module or application until coverage is established. Explain the uncertainty.
3. Mark the dependent evidence and corresponding checklist rows `stale` immediately. Record the reason and reopen affected completed stages. Preserve the original outcome and unresolved failures. If a table uses a fixed vocabulary, keep its original outcome and put the current status in **Gate evidence** with a row reference. A historical pass cannot close a stale check.

| Change | Revisit |
| --- | --- |
| Local spacing or layout | Affected screen, states and applicable sizes in stages 5 and 6 |
| Shared component, font or image | All direct and indirect consumers, relevant layouts and interactions |
| Palette or appearance policy | Consumers in supported modes, including system-controlled elements |
| Localized copy | Affected keys, languages, layouts and translation handoff |
| Business rules or navigation | Dependent model tests, state transitions, entry and return paths, required device routes |
| Toolchain, runtime, build settings or test plan | Reconfirm selected commands, affected products, preview overrides, runtime captures and executed test configurations |
| Documentation | Reconcile changed decisions and dependent checks. An editorial edit alone needs documentation review. |

For example, a button used directly in Checkout and through a wrapper in Cart affects both. An independent About screen can retain its comparison. Rechecking Cart alone leaves Checkout stale.

## Reuse and rerun

- Use `pending` for a new required check, `passed` or `failed` for an observed outcome, `stale` for a result that no longer establishes coverage, and `not-applicable` with a reason for an excluded case. Preserve the native stage and project statuses. Treat unavailable evidence as unverified. With a legacy manifest, add missing fields from the template as needed. Never assume an old pass covers undocumented inputs.
- Reuse a pass across sessions or revisions when the relevant inputs, execution conditions and coverage are demonstrably equivalent. Keep the original revision and evidence link. Rerun the smallest sufficient set of affected checks and record the new observations. Keep every required row in the report, including reused ones. Only reviewed evidence can restore a pass.
- Keep design inputs separate from app output. With an unchanged Figma pin, reuse matching cached context, assets and reference screenshots. A code edit can require a new app capture while the design reference remains valid. Preserve required live pin checks before stages 5 and 8. Follow the [acquisition rules](../../_figma-full-cycle-shared/references/figma-mcp-acquisition.md#cache) on a changed pin or cache miss. Route necessary reads through the single serial queue.
- Reconcile the result after every fix. Preserve mandatory stage gates, final project `verify` or equivalent, and required CI on the final inputs. A later change affecting those inputs invalidates the corresponding run. At each gate, keep it open while any result required there is stale, pending, failed or unverified. Keep CI required after PR creation pending until confirmed.
