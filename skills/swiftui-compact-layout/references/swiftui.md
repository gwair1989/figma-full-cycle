# SwiftUI compact implementation

## Locate the constraint

Measure the available content width after fixed siblings and gaps. In a custom Layout,
ask the text subview for `sizeThatFits(ProposedViewSize(width: textWidth, height: nil))`.
An unconstrained width can hide wrapping. Use the same proposal during placement.
Inspect minimum frames, `lineLimit(_:reservesSpace:)`, clipping and overlays. A temporary
`fixedSize(horizontal: false, vertical: true)` can expose suppressed height. It does not
undo truncation from a line limit or guarantee fit inside the parent.

For a confusing case, use the optional [debug modifier](TextFitProbe.swift) in a local
preview or development build. Apply `.modifier(TextFitProbe(label: "benefit-1"))` to
one suspect Text. It reports lines and truncation without logging copy. Requires an SDK
that provides Text.LayoutKey and iOS 18+ for the truncation flag. Remove temporary diagnostics
after inspection. A false flag does not rule out clipping by an ancestor or overlap by a badge.

## Prefer the smallest useful variation

A price wrapping inside one plan may need only a local spacing change. Try horizontal
gains that recover a line before reducing font sizes. For approved two-line headings,
compare a tighter leading token. Avoid tight leading for longer paragraphs. If an authorized
typeface has a narrower cut, compare it at the same size when it can remove a wrap.
Keep Dynamic Type and Bold Text behavior as required. Avoid arbitrary tracking, one-line
limits or scaling body text to make a check pass.

If several blocks need coordinated changes, share the hierarchy, state owner and actions.
Resolve density to project tokens locally. Keep shared components' regular defaults intact.
On targets supporting ViewThatFits (iOS 16+), a pattern inside the view is:

```swift
private enum Density { case regular, compact }

var body: some View {
    ViewThatFits(in: .vertical) {
        content(.regular)
        content(.compact)
    }
    .background { screenBackground }
}
```

Both candidates must receive the intended width and a finite available height. A vertical
ScrollView can remove the height constraint. ViewThatFits tests ideal sizes in order and
can display the last child even when it overflows. For earlier deployment targets use the
project's supported layout mechanism. Keep interactive state outside variant branches.

- Let the illustration yield first. Bound its minimum and maximum locally, preserve aspect
  ratio and give its slot lower layout priority than protected text. For the fit test,
  advertise the slot's minimum as its ideal height when the component can actually compress
  that far. A fixed frame at that height would prevent regrowth. Check the component's
  real response to proposals. A spacer or nested fixed frame can consume the recovered room.
  Trim an asset's transparent margins as a fraction of its rendered height: a fixed trim
  measured at full size cuts into the neighbouring gaps when the artwork shrinks.
- Keep the header, footer and main content inside the safe area. Backgrounds can extend
  independently. Check badges and shadows at their drawn bounds. An overlay can extend
  beyond the space its parent reserved.
- Test the regular/compact transition just above and below the measured boundary, varying
  width and height independently. The boundary is the regular variant's minimum height: the
  failing available height plus its shortfall. Probe it in a fixed-size preview a few points
  either side, then on the nearest supported device on each side; name both in the report.
  Verify the regular view wins when artwork alone can yield.
  Recheck on native targets and with relevant translations, storefront prices and loading
  states. Preserve the chosen plan and keep the primary action stable through transitions.
  If supported accessibility sizes need a different flow, follow its approved requirements.

Apple references: [ViewThatFits](https://developer.apple.com/documentation/swiftui/viewthatfits),
[Text.LayoutKey](https://developer.apple.com/documentation/swiftui/text/layoutkey/anchoredlayout),
[truncation](https://developer.apple.com/documentation/swiftui/text/layout/istruncated),
[typography](https://developer.apple.com/design/human-interface-guidelines/typography).
