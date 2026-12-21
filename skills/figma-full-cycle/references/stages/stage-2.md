# Stage 2 — Assets

**Read before starting:** nothing beyond the resolved Images and Accessibility contract rows. The vector/raster, catalog/namespace and rendering-intent rules live in the sub-skill, not here.

## Role binding

`asset-import` (pinned `import-figma-assets`) against the stage 1 node-ID inventory recorded in the manifest and UI Plan, and the resolved Images contract line.

- Create accessibility-specific image variants or labels only for the corresponding enabled adaptation. UI-test identifiers require neither.
- Check SVG exports for a baked-in frame background (rect or gradient backdrop) — cut it before the imageset.

## Fallback

None. The sub-skill is pinned.

## Gate

- Build succeeds.
- Every asset is `done` in the checklist (exists, size/hash).
- Images and Accessibility contracts respected.
