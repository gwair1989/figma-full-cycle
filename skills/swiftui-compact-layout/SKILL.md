---
name: swiftui-compact-layout
description: 'Diagnose or fix SwiftUI screens that must fit without scrolling on iPhone SE or other short displays. Use for clipped headers or footers, cramped paywalls, onboarding, optical spacing around text and illustrations, or compact density when an extra line breaks the layout. Supports screenshot-only review and implementation without Figma. For a general device-matrix audit use swiftui-adaptivity-check.'
---

# SwiftUI Compact Layout

Keep the content, hierarchy and actions of a single-screen design visible together in the
available safe area. Preserve the regular layout wherever it fits. SE is a test case.
Select the layout by available space and actual content.

## Scope

For Xcode operations verify Xcode 27.3+ in the selected environment, locally and on CI. Reuse current version evidence or check `xcodebuild -version`. Report an older or unknown toolchain and continue independent inspection.

- Accept a view, project, failing configuration or supplied captures. Use the user's language.
  This folder works alone. No Figma, plugin, build tool, report file or sibling skill is
  required to analyze supplied evidence. A screenshot cannot establish touch bounds or code.
- Review requests get findings and ranked proposals only. For authorized fixes, use the
  project's build, capture, design system and accessibility conventions. Respect intentional
  scrolling, lists and keyboard behavior. Resolve genuinely unclear scroll intent before
  changing it. If everything already fits, leave the regular layout alone.
- When called from a pipeline, reuse its layout rules, state mapping, permissions, decisions
  and evidence paths. Return affected cases and evidence to the caller. Never start another
  audit, update its manifest, commit, or declare a pipeline stage passed here.

## Diagnose before editing

1. Identify required content and grouping, adjustable decoration, supported sizes, reference,
   text settings and states. Protect actions, reading order, prices, conditions and links.
   Capture the failing and reference devices **before** edits with matched data, locale,
   type size and appearance. Reuse equivalent evidence. Label missing baselines.
2. Read [measurement and optical spacing](references/measurement.md). Separate available
   height from screen height, minimum content from preferred artwork size, and actual
   clipping from decorative overflow. Find the row or constraint setting each block's height.
   Check safe-area misuse, fixed frames, accidental reserved space and overlays first.
3. Estimate the shortfall in points with the illustration at its permitted minimum. If the
   offscreen extent is unknown, give a bound or say unknown. Compare visible landmarks
   separately. For extra lines, find the smallest width gain that removes the wrap and
   measure how much height the **parent** releases.

## Choose and implement

- Try regular flexibility first. Let bounded artwork and flexible whitespace yield. Look for
  unused internal space above/below glyphs or inside assets **before** shrinking the subject.
  Compare viable changes by recovered parent height, visual cost and stability. Prefer a
  local fix to switching the whole screen. Stop when the requirements hold.
- For a density change use [SwiftUI implementation and probes](references/swiftui.md).
  Compare existing spacing tokens, card insets, title and secondary styles, then paired
  button typography and padding. Apply only useful changes. Give spare height back to the
  visual focal point up to its intended size. Preserve meaningful grouping and touch regions.
- Run **Auto** when the brief, the caller or an approved project decision asks for a compact
  variant or names this skill for the fix; otherwise run **Interactive**. Interactive: if
  regular flexibility is exhausted and a design choice is unresolved, show the affected
  capture or path, deficit, recommendation and viable trade-offs together. Ask once for the
  missing decision. Auto: proceed within the brief and approved project choices.
- A prior decision covers elements of the same role. A value carried to an element of another
  kind (a plan card's inset applied to a plan row) is a new choice: in Interactive put it in
  the one question; in Auto apply it and return it, with its saving, for confirmation.
  Changing required copy, removing content, adding scroll, or changing the design system
  beyond that scope requires a product decision. Never silently shrink body text, clip,
  globally scale the view, hardcode device checks or use screen offsets to conceal overflow.
- If compact still fails, report the remaining constraint and a concrete alternative.
  Preserve access to all content at supported text sizes. Do not mark a last fallback as fit
  just because it rendered. For a worked example read [P1](references/paywall-p1.md).

## Verify and return

- Build and run relevant tests for changes. Keep smallest/largest previews for geometry
  changes. Check native captures on the smallest, reference and largest supported sizes,
  including differing safe areas where applicable. Probe both sides of the fit boundary.
  Match the caller's coverage when narrower and identify unverified cases.
- Review actual glyphs, artwork, grouping, edges, controls and hit regions. Verify relevant
  translations, price formats, text sizes and state changes. Check selection, focus and
  action positions through loading and transitions. A preview alone cannot verify interaction.
- Show compact-device before/after side by side at equal point scale when available, plus
  the reference pair or evidence paths. Distinguish a design mock from a runtime baseline.
  Report the measured cause, changes, height recovered and reused, checks and gaps. Record
  any actual owner decision with date and scope in the existing project record when applicable.
  Separate inferred recommendations from accepted decisions. Return a remaining failure or
  unverified result explicitly where evidence falls short.
