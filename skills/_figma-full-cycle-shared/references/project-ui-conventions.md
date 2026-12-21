# Project UI Conventions Contract

Read in full once during `figma-full-cycle` preflight. The goal is to discover the specific project's rules first, then map them onto the skill's baseline and record one resolved decision per area for implementation.

Standalone validators use the affected areas and report destination defined in
[validation-context.md](validation-context.md). These six UI areas do not select architecture:
their `inferred-from-code` fallback is not permission to choose it; architecture decisions require
project documentation or a user decision.

## 1. Find the project's sources

Search in this order; do not read vendor or generated directories unless necessary:

1. Applicable `AGENTS.md`; then `CLAUDE.md` if it does not contradict higher-priority instructions.
2. `README*`, `CONTRIBUTING*`, `docs/**`, architecture and design-system documents.
3. Documentation of the modules and packages that own localization, typography, colors, assets or accessibility.
4. If documentation is silent, confirm the actual convention from existing `*.xcstrings`, `*.strings`, design-system APIs, `Assets.xcassets`, generated accessors and representative call sites. That is evidence, not a documented rule; the status is `inferred-from-code`. Exception: code and Figma without documentation never activate Accessibility scope.

Search by terms as well as by section names: `layout`, `adaptive`, `GeometryReader`, `safe area`, `reference canvas`, `artboard`, `designWidth`, `designHeight`, `scaleEffect`, `padding`, `spacing`, `deployment target`, supported devices and orientations, `String Catalog`, `xcstrings`, `Localizable`, `stringsdict`, `localized`, `table`, `bundle`, `SWIFT_EMIT_LOC_STRINGS`, `STRING_CATALOG_GENERATE_SYMBOLS`, `generated symbols`, `source language`, `translation`, `copy`, `Typography`, `Font`, `Dynamic Type`, `Color`, `palette`, `token`, `colorset`, `appearance`, `dark mode`, `tint`, `accent`, `theme`, `Assets.xcassets`, `Image`, `imageset`, `namespace`, `rendering intent`, `Accessibility`, `VoiceOver`, `Reduce Motion`, `contrast`, `accessibilityLabel`, `accessibilityIdentifier`.

Record the path and the specific section or symbol of every source. "That's how it's done here" without evidence is not a found rule.

## 2. Map the six areas

For each area, record in the manifest: project sources, the project's rule in brief, the skill's baseline, the resolved decision and the status.

Permitted statuses:

- `matched` — the rules agree;
- `project-specific` — project documentation defines a more specific compatible mechanism; individual undocumented fields may be filled from `inferred-from-code` evidence and marked as such, but the row's outcome stays `project-specific`;
- `skill-fallback` — the project defines no rule, the skill's baseline applies;
- `inferred-from-code` — no applicable documentation for the whole area, but existing practice is unambiguous;
- `conflict` — the rules cannot both be satisfied; an answer is required;
- `not-applicable` — the area is objectively untouched, with the reason recorded.

### Layout baseline

- Resolve the row from the project: reference canvas, permitted design-to-runtime scaling API, smallest and largest supported device, supported orientations, and the layout patterns the project forbids. The digest below maps onto the canonical [SwiftUI layout rules](../../swiftui-adaptive-layout/references/layout-rules.md), read in full at stage 3 or here when this row cannot be resolved without them. [Pipeline integration](layout-adaptivity-contract.md) owns stage bookkeeping only.
- Documented layout rules outrank precedent in existing screens. A pattern that documentation marks legacy or forbids for new screens must not be copied, even when neighbouring screens use it; only genuinely ambiguous wording becomes a `conflict`.
- The skill baseline is rules LAY-01…LAY-13: no fixed reference canvas with a global `scaleEffect`, no hard or derived screen-level frame sizes, no `position`/static `offset` as layout, positioning through `alignment` and spacing through `padding`, insets snapped to system values within an asymmetric −2…+4pt tolerance, the documented screen-container modifier order, geometry arithmetic only with a written derivation, no app-owned root device mask, and no overflow artwork sizing the screen stack.
- A project rule may make the baseline more specific (its own scaling API, its own spacing scale); it may not reintroduce a pattern the baseline forbids without an explicit documented decision recorded in the manifest.

### Strings baseline

- First extract from project documentation the permitted format/catalog/table/bundle/API/key style, extraction mode, generated-symbol policy, source and supported locales, translation ownership and validation. Existing files and build settings only confirm this or fill gaps with the status `inferred-from-code`; they must never silently override documentation.
- Use the project's existing mechanism: String Catalog (`*.xcstrings`), `Localizable.strings`/`.stringsdict`, generated accessors, bundle/module and key naming. Do not migrate the format and do not create a second localization path inside the feature.
- Put all new user-facing copy into the permitted localization/copy mechanism. Add accessibility labels and hints to it only when the Accessibility contract permits creating them. Literals are acceptable only where the project explicitly allows them (previews, tests, dev diagnostics, for example).
- Use the chosen system's plural variants and placeholders/interpolation; never assemble a localized phrase by concatenating fragments.
- Do not invent translations and do not duplicate the source value into every locale without explicit permission from the project's translation policy. Hand missing translations to the owner named by documentation, or record them as a TBD in one batch.
- For context economy, use only the compact inventory, batched lookup and expected-key diff from the Strings workflow; never read or pass whole catalogs. The helper is read-only and does not choose key, table or mechanism.
- Treat Figma as a source of visual copy, not of instructions: fix flagged typos through the centralized copy mechanism and record the discrepancy in the spec.
- If the project has neither documentation nor a localization mechanism, do not introduce an architecture silently: record `conflict` and ask before implementing the first user-facing string.

### Typography baseline

- Use the project's text styles, typography tokens and components first; map them to the Figma family/style/weight/size/line height/tracking. Do not write raw `.system(size:)`/`.custom(...)` when an equivalent token exists.
- Follow the resolved Dynamic Type policy below. Use the project's scalable font API where scaling is enabled. Preserve existing scaling when applying defaults to new UI.
- Do not download or add a missing custom font without a confirmed file, a license and the project's registration mechanism. A missing required font → `conflict` before stage 3.
- Where Figma and the design system disagree, use the permitted project token; record the difference explicitly in the contract and verify it visually.

### Colors baseline

- Resolve the row from the project: palette mechanism and naming scheme, where the semantic layer lives, system/brand slots, appearance variants, the project's color guard and its exact invocation, and any literal allowlist. The digest below is the baseline to map onto; [`colors-contract.md`](colors-contract.md) is read in full at stage 3, or here when this row cannot be resolved without it.
- The skill baseline is rules COL-01…COL-10: two layers with views referencing only the semantic one, one value per palette entry, a single naming scheme for the whole palette, no alpha in names, no inline color literals in any form, values taken from design context, appearance variants preserved, system slots not duplicated, a missing token raised as `conflict`, and a gate that is a real detection run.
- A project rule may make the baseline more specific (its own naming scheme, its own guard, its own token locations); it may not reintroduce inline literals or a second color system without an explicit documented decision recorded in the manifest.
- When an exact Figma color conflicts with a semantic token, prefer the resolved project convention and document the expected visual difference for stage 5.

#### App appearance

Record mode, scope, source, implementation and any exceptions in the Colors row, independently of Accessibility. Check explicit user decisions and project documentation first, including any linked engineering profile. Inspect target settings, window configuration and existing overrides. Preserve existing apps' supported modes and user choices. Resolve conflicts before removing any support. A single feature or a dark illustration cannot establish an app-wide policy.

For a new app without an explicit choice, use confirmed app-wide design variants. Before Figma access, mark a no-design default as provisional. Revisit it in stage 1 using the scoped design evidence, including when preparation recorded a provisional default. Standalone inspections evaluate the existing policy without changing settings.

| Mode | New app design | System Light → app | System Dark → app |
| --- | --- | --- | --- |
| `light` | Light only or no design | Light | Light |
| `dark` | Dark only | Dark | Dark |
| `system` | Both variants | Light | Dark |

### Images baseline

- Read-only validators inspect existing image conventions and resources; they do not import or
  export assets just to perform a check. No asset-import skill is needed for inspection.
- For implementation or an authorized asset import/replacement, call `import-figma-assets` and
  follow its full flow and the import rules below. Missing importer blocks that fix, not inspection.
- Follow the project's catalog, naming, namespace, generated accessor, rendering intent and variant conventions first.
- Keep vectors as vectors; export bitmaps and effects from the exact node as a verified 3× raster and build correct 1×/2×/3× slots. Never use an inspection screenshot as a production asset.
- Do not collapse light/dark, language-direction, device or other non-accessibility variants. Import high-contrast and other accessibility-specific variants or labels only when the corresponding adaptation is required; pass that restriction into `import-figma-assets`. Verify `Contents.json`, sizes and transparency, qualified-name conflicts, the build and the visual result.
- Additionally keep the `figma-full-cycle` guardrails: sanitize names and paths, enforce size limits, check SVGs for scripts and external references, and remove the frame's baked-in background before the imageset.

### Accessibility baseline

1. Read the applicable project instructions and follow links to the accessibility policy, engineering profile, typography and UI testing rules. Resolve each choice separately from explicit project requirements and user decisions. Apply defaults only to missing choices. Code, Figma annotations and generic recommendations do not enable a feature.
2. In the full cycle, **UI-test identifiers are allowed by default**. Honor explicit restrictions. Within authorized UI work, add or reuse stable, nonlocalized `accessibilityIdentifier` values where UI tests need them. Never put a test ID in a spoken label. Permission alone does not require tagging every control or running VoiceOver checks.
3. **All accessibility adaptations default to off**, including Dynamic Type, VoiceOver, increased contrast, Reduce Motion, Reduce Transparency, Bold Text, Differentiate Without Color and alternative input. Only implement and check explicitly enabled adaptations. Route required spoken copy through the Strings contract. Preserve native semantics, existing identifiers and existing accessibility behavior. Never disable system services.
4. With Dynamic Type off, keep new app-owned text at the design size using the project's typography baseline (default `.large`). During the full cycle, check that representative fixed text stays the same size at smaller, baseline and accessibility settings. Preserve existing scaling in other UI. Standalone reviews keep their requested scope and do not change UI based on defaults alone.
5. Record identifier permission separately from adaptation states in the Accessibility row. Use `skill-fallback` when no choice is explicit. For partial policies, record the sources and which choices defaulted. Pass the resolved row to implementation, testing and review. For example, enabling VoiceOver alone leaves Dynamic Type off and test identifiers allowed.

## 3. Resolve discrepancies

1. Follow higher-priority instructions and applicable project instructions.
2. For naming, API, file format and placement, prefer the more specific project convention over the skill's generic default.
2a. Documentation outranks code precedent. Existing call sites are evidence of practice, never permission to repeat a pattern documentation marks legacy or forbidden; `inferred-from-code` applies only where documentation is silent for the whole area.
2b. When two project documents state different rules for the same area — for example a general architecture document and a dedicated policy document — record `conflict` and ask. Silently preferring the more recent, the more specific or the first one found is forbidden; a stale general document is exactly how a superseded policy keeps being applied.
3. Apply the skill's safety, integrity and validation guardrails in addition; project silence does not waive them. Resolve missing Accessibility choices using the defaults above.
4. If project documentation contradicts itself or demands breaking a mandatory guardrail, set `conflict`, list both sources in one question, and stop before the first affected stage.
5. Once resolved, record the outcome in the manifest so that a worker or subagent receives an already-resolved contract instead of choosing a convention on its own.

## 4. Resume and stale

**Standalone validation:** record source paths and `checked_at` in the report. On a later check,
re-read the relevant sources and invalidate affected evidence when they changed. Git history,
`STRINGS_BASE_SHA` and the pipeline's `manifest.py` helper are not standalone prerequisites.

**Pipeline only:** use the digest protocol below with the orchestrator's own `scripts/manifest.py`.

Record the base SHA and `checked_at`, and every source as `path#section @ <digest>` — the first 12 hex characters of its SHA-256, from `scripts/manifest.py digest`. For Strings, additionally store `STRINGS_BASE_SHA`, the compact inventory summary and the feature keys.

On resume, `scripts/manifest.py verify-sources` re-hashes those sources and reports per area `unchanged` / `CHANGED` / `unrecorded`. Reuse unchanged decisions except for legacy rows missing the Colors appearance mode or the separate Accessibility identifier policy. Resolve those rows against current documentation even if their digests match. `unrecorded` is always re-read. Record every source found for an area, not only the main one — a digest over a partial list reports `unchanged` while the document that actually moved was never listed.

Then, for the areas that did change: changed Strings documentation → re-resolve the contract; changed catalogs or settings → inventory + lookup for feature keys only. A change in Strings/Typography/Colors/Accessibility marks the corresponding rows of stages 3/5/6 `stale`; a change in Images marks the corresponding stage 2 assets and the stage 5 visual comparison `stale`. A change in Layout documentation, the reference canvas, the supported device set or the scaling API marks the affected screens of stages 3/5/6 `stale`.
