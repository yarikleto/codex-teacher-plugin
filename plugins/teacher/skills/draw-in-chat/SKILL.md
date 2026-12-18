---
name: draw-in-chat
description: "Sketch a concept with text in chat. Use for a short sequence, process, structure or comparison with up to ten parts."
---

# Draw in chat

Teach in English. Follow the [tutoring guide](../../references/tutor.md).
Use [progress operations](../../references/progress.md) only for an active course.

## Pick the form

| The idea is about | Draw |
| --- | --- |
| Messages or steps in order | Sequence diagram |
| Decisions and states | Flowchart |
| Bytes, fields, memory layout | Grid or table |
| Parts and how they connect | Boxes in layers |
| Two things side by side | Two columns |
| Parents and children | Tree |

## Characters

| Purpose | Characters |
| --- | --- |
| Boxes and lines | `─ │ ┌ ┐ └ ┘ ├ ┤ ┬ ┴ ┼` |
| Emphasis | `═ ║ ╔ ╗ ╚ ╝ ╠ ╣ ╦ ╩ ╬` |
| Optional links | `┄ ┆` |
| Arrows | `→ ← ↑ ↓ ↔ ▶ ◀ ▲ ▼` |
| Bars | `░ ▒ ▓ █` |
| Omitted elements | `⋮` and `⋯` |

Use a consistent set of characters. Draw RFC-style headers entirely in ASCII.

## Examples

```text
  Client              Server
    │                    │
    │   SYN (seq=x)      │
    │───────────────────▶│
    │                    │
    │  SYN-ACK (seq=y)   │
    │◀───────────────────│
```

```text
  ┌─────────┐
  │  Start  │
  └────┬────┘
       ▼
  condition? ──no──▶ Action B
       │
      yes
       ▼
  Action A
```

Write a decision as `condition?` with labeled branches.

## Steps

1. Check the facts the diagram will state, and keep the source link.
2. Draw it in a `text` code block at most 78 characters wide. Pad the
   boxes, center the connectors and count columns for alignment. Split large
   diagrams at about 40 lines or 10 parts.
3. Explain the main relationship and one common misunderstanding underneath.
4. When a saved copy is requested, save the diagram and explanation to `docs/<concept>.md` and record it with `seen` (`"activity": "diagram"`).
