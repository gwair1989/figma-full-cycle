# Measurement and optical spacing

## Establish what is actually too tall

Use the height offered to the content after system and fixed chrome. Subtract an inset only
if the proposal still includes it. At the actual available width, compare minimum required
content height with that offer, counting each spacer, inset and safe area once. Include
protected text at its natural wrapped height. A hidden header and footer may be two symptoms
of one centered, oversized stack. Such a stack overflows evenly at both ends: twice the
displacement of a top landmark from its reference position, relative to the safe area,
estimates the shortfall. Report it as derived, not measured.

Compare corresponding landmarks on same-state captures. Use distances between adjacent
landmarks so screen translation cancels out. Measure the common visible span if endpoints
are clipped. Never infer the full shortfall or exact SwiftUI frames from that span.

Read landmarks from frames the running view reports when available: a UI hierarchy snapshot
or accessibility frames give points directly. From a capture, divide pixels by its known
pixels per point and state the precision (about ±1 pt by eye).

Optional [height budget](../scripts/height_budget.py), Python 3 standard library, read-only.
Pass matching, ordered vertical coordinates **in points**, top to bottom. Positive changes
show who received height. A negative total shows how much shorter the measured span became.

```sh
python3 scripts/height_budget.py --before 22.5 195 393 417 541 601 655 \
  --after 60.5 242 392 404 507 567 615 \
  --labels hero benefits gap plans conditions button
```

## Inspect the gap, not just the token

- Compare the last visible glyphs, text line box, explicit gap, image frame, aspect-fit
  letterboxing, internal transparent margins, glow and main subject. For adjacent nonoverlapping
  frames the visible gap includes the unused space on both sides of the explicit gap.
  Re-measure after resizing. Proportional asset margins change as artwork grows.
- Try the next smaller spacing token, including zero when allowed. Review the closest contours
  and perceived weight at actual size. If visual separation survives, restore illustration
  height before expanding a spacer. Retain shadows, optical centering and breathing room.
  Avoid destructive asset trimming. An approved alternate crop is a separate design option.
- Inspect descenders, accents and taller scripts. A phrase without descenders can exaggerate
  spare space. Check the actual translations and backgrounds. Use a separator or distinct
  surface as a grouping cue. Keep related labels closer than unrelated ones.
- A small icon can have a large interaction area. Preserve project targets (typically at least
  44 × 44 pt on iOS), check neighboring targets independently and test taps without side effects.
  A transparent area can be active.

Optional [artwork bounds](../scripts/artwork_bounds.swift) uses macOS Swift and ImageIO.
For a transparent raster, compare two alpha thresholds. For an opaque screenshot, supply
a region containing only the subject with a clear left edge and a locally uniform horizontal
background. Each row uses its leftmost pixel as the background. The tool reports bounding
boxes in original pixels, top-left origin, exclusive right/bottom. Run from this skill folder.

```sh
swift scripts/artwork_bounds.swift artwork.png
swift scripts/artwork_bounds.swift se-after.png 215 240 320 235
```

Thresholds approximate faint and stronger coverage. Neither is a semantic object boundary.
Noise, foreground at the sample edge, horizontal gradients or neighboring text can invalidate
the result. Verify visually. For opaque assets, vectors or unavailable tools, inspect the
artboard and a native render directly. No tool output is a pass criterion.

## Compare changes independently

Hold font, content and height constant. Test the width where a wrap disappears and the nearest
permitted insets or icon gap. For top-aligned neighbors, the taller child sets the row height.
A 44 → 27 pt text change beside a 40 pt icon wins just 4 pt. Equal-height plan cards can win
zero if the other plan still dominates. Re-measure the parent after each candidate: pass the
density values as parameters and render every candidate at the failing size in one preview
or debug host, so one build measures them all. When only device builds can measure, measure
the combined change once and label per-change savings as estimates. Avoid
adding savings from alternatives that remove the same line. Keep intentional reserves that
prevent the primary action jumping as data loads.
