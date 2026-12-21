---
name: figma-feature-spec
description: 'Use when given a Figma frame link/URL for a whole feature or flow and a written spec is needed before any coding — turning the frame''s child screens into a pre-implementation spec document. Triggers: "write a spec from Figma", "break down the frame into screens", "figma flow to spec", "feature spec from frame", pre-implementation design doc from a Figma parent frame.'
---

# Figma Feature Spec

## Overview

From a link to the **parent frame of a feature in Figma**, generates a **written spec document**
(stage 1, before any implementation): screen list, navigation map, per-screen asset inventory and a
draft checklist of implementation tasks.

Cover the screen spec, the asset inventory (node IDs for `import-figma-assets`) and the implementation task checklist for stage 3. In **handoff only** mode return these findings to the caller without writing a file. Otherwise produce one Markdown document.

**Spec only. Do NOT write code or UI (stage 3), and do NOT import assets (stage 2).** Product decisions
(whether a field is required, API vs static data, final navigation) are **never invented** — they go
to "Open questions / assumptions".

Use [the template](templates/SPEC.template.md) as the document structure for default Markdown output and as a coverage checklist for a handoff.

## Prerequisites

- Figma MCP connected and authenticated. Before any Figma tool call, load the Figma workflow skill your agent's catalog actually registers — take the name from the live listing, not from memory; inside `figma-full-cycle`, reuse the `design-to-code-workflow` binding from the capability ledger. If nothing is registered, proceed without it rather than declaring a name that is not loaded.
- A link to the **parent** frame containing every screen of the feature — not to a single screen.

## Inputs

- **Required:** a Figma URL shaped `https://figma.com/design/:fileKey/:name?node-id=1-2` → extract
  `fileKey` and `node-id`.
- Optional: feature name (otherwise taken from the frame name), output path (default
  `docs/<FEATURE>_SPEC.md`), an explicit architecture decision from the user for this feature.
- Inside the full cycle, use the caller's selected output mode and existing requirements. In handoff only mode, the caller owns all project writes.
- Inside `figma-full-cycle`, the [single reader](../_figma-full-cycle-shared/references/figma-mcp-acquisition.md#single-reader) supplies all Figma evidence. Reuse the parent's preflight map and cached child context. Delegates return gaps to the main thread without making MCP calls.

## Resolve the architecture

Before drafting the Architecture note, reuse the resolved Project architecture contract when running inside `figma-full-cycle`. For standalone use, read applicable project instructions, `README*`, architecture documents / ADRs and module documentation. If no explicit user decision is already available and those documents are missing, ambiguous or contradictory, ask the user which architecture to follow before completing the spec. Do not infer the choice from source code, dependencies, Figma or installed skills.

Record the selected architecture and its source (`path#section` or user decision) in the Architecture note, with the state ownership, navigation and dependency boundaries needed for this feature. Code may confirm implementation details within that choice. There is no default architecture or mandatory reducer / Store structure; copy and asset conventions still follow the project.

## Workflow

1. **Parse the URL** → `fileKey` + `nodeId`.
2. **`get_metadata`** on the parent frame → inventory of child frames: `node-id`, name, `w×h`. This
   is the map of screens and states.
3. **Group into unique screens.** Several frames are often states of one screen (deduplicate by name
   or visual: empty/typing/filled/selected). For a page view / page indicator across frames of one
   flow, read [Single-flow pagers](../swiftui-adaptive-layout/references/layout-rules.md#single-flow-pagers)
   from the bundled `swiftui-adaptive-layout` skill. Record one pager's ordered page states,
   shared/changing regions, selected-page owner, inputs, animation and their provenance in the spec.
   Obtain a screenshot for each unique screen and visually distinct pager state. In the pipeline,
   use scoped design context first and request a separate screenshot only when existing evidence
   is missing, stale or inadequate. For standalone specs, fetch only the context and screenshots needed.
4. **Fill the template block per screen:**
   - **Text entry:** for screens with editable text, choose and record dismissal using
     [Keyboard dismissal](../swiftui-adaptive-layout/references/layout-rules.md#keyboard-dismissal).
   - Description derived from the visual (what the screen is, key elements).
   - **Asset inventory:** node-ids of icons, photos and illustrations that stage 2 will feed to
     `import-figma-assets`; classify raster vs vector; propose an asset name. Mark a complex masked
     illustration as "flatten export".
   - Draft logic: State / Actions / Navigation / Data-API=TBD. State and Actions describe data and interactions conceptually; they do not prescribe framework types or an architecture.
   - `View: _TBD_ (suggested <Name>View)`.
   - Implementation task checklist (what to build, which states, which assets).
5. **Navigation map (mermaid)** — from frame order, names and CTA buttons. Mark guessed edges with `?`.
   Keep page changes inside their pager; distinguish recorded pager defaults from prototype/user
   requirements and from unresolved navigation beyond the flow.
   For established pushes from a tab root, record
   [tab bar visibility and return actions](../swiftui-adaptive-layout/references/layout-rules.md#tab-bar-visibility-on-push-and-pop).
6. **Copy typos** — find them (e.g. "Add animail", "Galery"), mark `⚠️ typo`, and note "the code uses
   the corrected string through the centralized copy mechanism".
7. **Open questions / assumptions** — collect what remains unresolved after checking requirements, user decisions and design evidence, including required fields,
   source of reference data (API vs static), field dependencies, what ships as a stub, back
   behavior, exit point.
8. **Deliver.** For handoff only, return structured findings with source references, proposed scenarios and unresolved questions. Stop before any file write. For Markdown output, update the selected path in place, preserving existing decisions and unrelated edits. Return its path and the screen, asset and open question counts.

## Quick Reference — Figma MCP

| Need | Tool |
|------|------|
| List of child frames | `get_metadata(fileKey, nodeId)` |
| Screen image | `get_screenshot(fileKey, nodeId)` |
| Copy / colors / dimensions / assets | `get_design_context(fileKey, nodeId)` |
| Variables and tokens | `get_variable_defs(fileKey, nodeId)` |

At stage 1 assets are **inventoried only** (node-id + classification). Downloading and
`download_assets` belong to stage 2.

## Guardrails

- **Never invent product decisions.** Keep unresolved behavior in "Open questions" as
  a `TBD`. Record the referenced layout defaults as UI
  implementation decisions. Attribute observed behavior to its actual source.
- **Spec only:** no code or asset import. Write only the selected Markdown file in document mode. Handoff only is read-only.
- **Output language follows the user's language** — the language of the request, unless the user asks
  for another. Structural markers stay as the template defines them so downstream stages can parse
  the document.
- **Copy:** the spec carries corrected strings, design typos are flagged, and typos never leak into
  the "strings for code" section.
- Follow project rules (AGENTS.md / CLAUDE.md): write only in the selected project checkout and preserve the recorded base.

## Common Mistakes

- A link to one screen instead of the parent frame → `get_metadata` returns almost nothing; ask for
  the link to the flow's container frame.
- Treating every frame as a separate screen → collapse states of the same screen instead.
- Reading the asset inventory as "download now" → it is only node-ids for stage 2.
- An empty navigation map → derive at least the linear chain from frame order and mark uncertain
  edges with `?`.
- Calling `get_design_context` on every frame in sequence → expensive; call it where details are
  genuinely needed.
