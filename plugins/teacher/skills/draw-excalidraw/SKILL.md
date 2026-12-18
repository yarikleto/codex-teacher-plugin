---
name: draw-excalidraw
description: "Draw an editable Excalidraw teaching diagram. Use for a multi-part architecture, detailed process or visual roadmap."
---

# Editable diagram

Teach in English. Follow the [tutoring guide](../../references/tutor.md).
Use [progress operations](../../references/progress.md) only for an active course.

Use [the palette](references/color-palette.md), [element templates](references/element-templates.md)
and [binding rules](references/json-schema.md) before writing the diagram.

## Design

- Choose the relationship the student should understand. A time-ordered
  sequence reads left to right, dependencies top to bottom, alternatives
  side by side, a feedback loop around a cycle. Use regions for subsystems.
- Keep a simple explanation to 5–15 elements. For a larger subject, lay out
  the overall flow first, then place concrete examples or annotated data
  close to the step they explain. Leave the high-level path readable at
  reduced zoom.
- Use English for all labels and explanations. Pick a short title. Label arrows with verbs.
  Show state or category with both words and color. Verify technical facts
  and cite any sources consulted in an unobtrusive footer.
- Use a 20 px grid, at least 40 px between unrelated objects and 20 px
  internal padding. Prefer 28 px titles, 20 px labels and 16 px notes.
  Wrap long lines. Keep the sheet about 1400 px wide. Use straight
  connectors or deliberate orthogonal bends, clear of labels.

## Create and check

1. Build sections separately with unique descriptive IDs (`client-box`,
   `client-label`, `request-arrow`). Connect sections last. Combine all
   elements into one scene. Use `groupIds` for related movable sets.
2. Keep labels editable. Each bound text element must refer to its shape
   via `containerId` and be listed in that shape's `boundElements`. Both
   ends of an arrow must point at real IDs and each connected shape must
   list the arrow. Follow the local schema for all other fields.
3. Verify valid JSON, unique IDs, two-way bindings and a readable layout.
   Use a local preview when available. Never upload the scene yourself.
4. Write `docs/<concept>.excalidraw` and a companion `docs/<concept>.md`
   walking through the main relationship and one frequent misunderstanding.
   Keep existing edits. When called for a roadmap, use the roadmap's own
   filenames, checklist and single activity log instead.
5. For a tracked standalone diagram use `seen` with activity `diagram`,
   the file path and any known slugs. Link the file and explain that an
   Excalidraw-compatible editor can open it locally.
