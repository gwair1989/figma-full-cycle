# Stage 7 — Business logic

**Read before starting:** the resolved Project architecture contract from the manifest. Reuse the state ownership and interaction interfaces established at stage 3; the UI Plan is already in session.

In `ui-first`, this stage waits for the requirements.

Read the active change referenced by the manifest before implementing behavior. Reconcile new user decisions there, update derived UI Plan references and resolve affected questions. Link each applicable acceptance scenario to its test or observed result. Use the project's task and evidence locations when defined.

When physical iPhone routes are authorized and in scope, run them through `physical-device-control` per [`../device-validation.md`](../device-validation.md), with observed route results and evidence. This runtime walkthrough complements the automated tests below.

## Role binding

`app-architecture` (business rules, async work and dependencies implemented through the stage 3 interfaces under the resolved architecture) + `test-authoring`.

Follow [test scope and execution evidence](../../../_figma-full-cycle-shared/references/xcode-capabilities.md#tests-and-execution-evidence). Inspect existing packages, app-hosted and UI test targets and enabled plans before choosing a location. Use the cheapest boundary that exercises the behavior. If no suitable target exists, follow project rules for adding tests and confirm any unresolved infrastructure choice. Keep missing coverage open.

Plus:

- Runtime navigation for applicable success, error, cancel and back paths.
- Reuse the pager interactions implemented at stage 3; connect resolved completion, persistence
  and routes outside the pager here rather than replacing page changes with screen pushes.
- Reconcile the [screen cases](stage-1.md#screen-states-and-transitions) with the current requirements, including when resuming directly here. Resolve deferred decisions before implementing affected behavior.
- Use focused unit tests for business rules, state transitions, recovery and cancellation. Inject local responses, failures and controlled clocks through the project's dependency boundaries. Keep automated tests off the public network. For a supported retry, simulate a failed request and a successful response, invoke the retry action and verify the request count and resulting state. Never retry a failing test to obtain a pass.
- Keep the project's time limits and approved UI routes. Reserve UI automation for agreed user journeys. Cover individual states in model tests and visual checks. Do not add a UI route per state.
- API = TBD → stub with a log entry.

For each applicable case record the actual result and link the test or observation in the existing change record or **Screen state checks**. Apply the [recheck rules](../rechecking-results.md) to any changed behavior, navigation or previously inspected UI. Distinguish behavior, appearance and runtime interaction. A model test alone cannot prove a visible error message.

Use the separately discovered `simulator-ui` route for runtime checks; preview snapshots do not
prove navigation or input. Record actual app/build, destination, actions and observed results.
For relevant regressions or project requirements, read
[Diagnostics and targeted tests](../../../_figma-full-cycle-shared/references/xcode-capabilities.md#diagnostics-and-targeted-tests):
launch configuration tests, Swift task inspection and bounded SwiftUI profiling are conditional.
Use permitted UI-test identifiers independently of VoiceOver. Run VoiceOver automation only when required by the resolved VoiceOver policy. No available diagnostic tool
creates an additional feature requirement.

## Fallback

No matching architecture skill → implement directly under the documented or user-confirmed architecture contract. An absent or conflicting contract requires a user answer; source-code precedent alone does not resolve it.

## Gate

- `ui_plan.py --phase production` passes.
- Logic, navigation and dependencies follow the resolved architecture contract.
- Required tests for this stage pass with executed cases. Preserve the full project gate at handoff.
- Required screen cases have passing evidence. Report unavailable checks as unverified and keep unresolved required cases open.
- Build succeeds.
- Required physical-device routes passed with reviewed evidence, or remain explicitly blocked; simulator success does not close them.
- TBDs in the log with a merge-blocking flag.
