# Stage 8 — Final

**Read before starting** (skip what the session already holds): load the bundled
[`swiftui-adaptive-layout`](../../../swiftui-adaptive-layout/SKILL.md) in review mode and read the
LAY-01…LAY-04, LAY-08…LAY-10, LAY-12, LAY-13 rules being re-detected in its canonical reference.
Read COL-01…COL-10 in the [Colors contract](../../../_figma-full-cycle-shared/references/colors-contract.md).

## Role binding

Recheck the live Figma pin through `design-source-read` before review. If the pin changed, reconcile affected mappings and reopen dependent checks. Use `code-review` and fix the findings.

- Repeat the applicable stage 3 layout and color checks against the feature base under [COL-10](../../../_figma-full-cycle-shared/references/colors-contract.md#col-10--the-gate-is-a-real-detection-run). Review new waivers individually.
- After fixes, [trace affected results](../rechecking-results.md) through shared consumers. Repeat applicable stages 5/6 for visual changes, the Strings gate for affected copy and stage 7 checks for changed behavior or navigation. Reuse current evidence for unrelated cases.
- If required physical-device routes were affected → repeat those checks through `physical-device-control`; no required row may remain failed, blocked, not-run or stale at finalization.

## Fallback

No stack-specific reviewer → a generic review command, else the agent's built-in review path. **The stage is never skipped.**

## Gate

- Review clean. Follow the project's existing verification record and problem registry when configured. Link significant failures, coverage gaps and remedies there before final checks. Keep the pipeline failure log as a compact reference.
- For [project visual regression](../../../_figma-full-cycle-shared/references/validation-context.md#project-visual-regression), verify affected pairs cover the final inputs and review all required differences. Confirm approved references were preserved unless their update was explicitly authorized.
- Review **Gate evidence** against the final inputs. No check required at this stage may remain stale, pending, failed or unverified. Run the project's final `verify` or equivalent on the final inputs. Inspect [execution evidence](../../../_figma-full-cycle-shared/references/xcode-capabilities.md#tests-and-execution-evidence), including the actual plan, configurations, case counts, budgets and warnings. Keep runner logs and result bundles local. If CI starts only after a PR, record it as pending and require it at the project's merge gate.
- Reconcile **Screen state checks** with the active requirements and UI Plan. Confirm each affected screen has evidence for its applicable behavior, appearance and navigation. Keep failed or unverified required checks open. Preserve the project's UI route list and time limits.
- Verify the active requirements references and run the project's final change checks. Trace the affected acceptance scenarios to evidence and record any gaps. A passing UI Plan alone cannot close a requirements check. Follow the project's separate approval and archival rules.
- No raw user-facing literals outside the allowed mechanism and no unexpected Strings keys.
- Layout and color detections clean or waived.
- Record the final verified inputs, evidence and local commit outcome under the [selected mode](../local-commits.md).
