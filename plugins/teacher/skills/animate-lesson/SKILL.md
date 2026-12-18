---
name: animate-lesson
description: "Make an offline, step-by-step HTML lesson. Use to visualize an algorithm, message exchange or system that changes over time."
---

# Animate a lesson

Teach in English. Follow the [tutoring guide](../../references/tutor.md).
Use [progress operations](../../references/progress.md) only for an active course.

The [template](template.html) contains a complete binary search lesson,
an offline player and a small drawing library. Replace the lesson content
and reuse the player, keyboard controls and themes.

## Steps

1. **Check the facts** the animation will show, and keep the source link.
2. **Read the template** and copy it to `docs/<concept>.html`. If that file exists, read it first and keep the student's changes.
3. **Replace only the part between `// __CONTENT_START__` and `// __CONTENT_END__`** with your `LESSON` object, your `STEPS` array, and optionally `drawBackground` and `drawOverlay`. Write the lesson, captions and source labels in English. Keep the player code and local-only design intact. Treat text as untrusted data. Encode it as JSON strings, escaping `<` as `\u003c` in the embedded script. Never paste student-supplied code into a drawing function.
4. **Check the result.** Remove leftover sample content and check the script
   for syntax errors. In a browser try play, step and both themes. If you
   cannot open it, say so.
5. **Tell the student** where the file is and that double-clicking it opens it in their browser. Offer to open it for them.
6. **For a tracked lesson** record it with `seen` (`"activity": "demo"`, the file, and the slug of the topic if it is a saved one).

## What you write

```javascript
const LESSON = {
  holdSeconds: 4,  // reading time after each step
  title: "TCP three-way handshake",
  subtitle: "How two computers agree to talk",
  sources: [{ label: "RFC 9293", url: "https://www.rfc-editor.org/rfc/rfc9293" }]
};

const STEPS = [
  {
    title: "Client sends SYN",
    explain: "The client asks to open a connection and proposes a starting number.",

    // Required. Called every frame while this step plays; progress runs 0 → 1.
    draw(ctx, progress, W, H) {
      drawArrow(ctx, W * 0.25, H * 0.25, W * 0.75, H * 0.25, { strokeColor: color('--accent') });
      drawMovingPacket(ctx, W * 0.25, H * 0.25, W * 0.75, H * 0.25, progress, 'SYN');
    },

    // Optional. What stays on screen once the step is over.
    drawResult(ctx, W, H) {
      drawArrow(ctx, W * 0.25, H * 0.25, W * 0.75, H * 0.25, { strokeColor: color('--accent') });
    }
  }
];

// Optional: drawn behind every frame (lifelines, grids, fixed labels).
function drawBackground(ctx, W, H) { }

// Optional: drawn on top of every frame (state labels, counters).
function drawOverlay(ctx, W, H, currentStep, progress) { }
```

`title`, `subtitle`, `explain` and source labels are shown as plain text, so write them as plain text. Only `http` and `https` source links are shown.

**Always give a step a `drawResult` when its `draw` shows something temporary**, such as a moving packet or a pop-up. Without it, `draw` at full progress stays on screen and temporary things pile up across steps.

## Drawing library

Every function takes `ctx` first. Options are optional.

```javascript
// Shapes
drawBox(ctx, x, y, w, h, { fill, stroke, lineWidth, radius, opacity })
drawCircle(ctx, x, y, r, { fill, stroke, lineWidth, opacity })
drawDiamond(ctx, cx, cy, w, h, { fill, stroke, lineWidth, opacity })

// Text
drawText(ctx, text, x, y, { size, weight, fillColor, align, baseline, maxWidth, opacity })
drawPill(ctx, text, x, y, { fill, textColor, size, px, py, opacity })

// Lines
drawArrow(ctx, x1, y1, x2, y2, { strokeColor, lineWidth, headSize, dash, opacity })
drawLine(ctx, x1, y1, x2, y2, { strokeColor, lineWidth, opacity })
drawDashedLine(ctx, x1, y1, x2, y2, { strokeColor, lineWidth, dash, opacity })
drawCurvedArrow(ctx, x1, y1, cpx, cpy, x2, y2, { strokeColor, lineWidth, headSize, opacity })

// Movement
drawMovingPacket(ctx, x1, y1, x2, y2, progress, label, { fill, textColor, size, width, height })
withGlow(ctx, drawFunction, glowColor, blur)
pulse(time, speed)                      // swings between 0 and 1

// Maths
lerp(a, b, t)   clamp(value, min, max)   easeIn(t)   easeOut(t)   easeInOut(t)
subProgress(progress, start, end)       // one part of the step, as its own 0 → 1
```

Use theme colors so the lesson works in light and dark mode. Use
`color('--node-a')`, `--node-b` and `--node-c` for actors, `--data` for
packets and `--accent` for highlights. Other variables include `--success`,
`--warning`, `--error`, `--info`, `--text`, `--text-muted`, `--surface`
and `--primary`.

## Sequencing inside one step

```javascript
draw(ctx, progress, W, H) {
  const arrow = subProgress(progress, 0, 0.4);      // first 40%: the arrow grows
  if (arrow > 0) drawArrow(ctx, x1, y, lerp(x1, x2, easeOut(arrow)), y);

  const packet = subProgress(progress, 0.3, 0.9);   // then the packet travels
  if (packet > 0) drawMovingPacket(ctx, x1, y, x2, y, packet, 'SYN');

  const label = subProgress(progress, 0.8, 1);      // finally the label fades in
  if (label > 0) drawPill(ctx, 'SYN_SENT', x1, y + 30, { opacity: label });
}
```

## Layout

- Position elements relative to the canvas with expressions like `W * 0.25`.
- Two actors at `W * 0.25` and `W * 0.75`; three at `W * 0.2`, `W * 0.5`, `W * 0.8`.
- Start near `H * 0.1` and leave about `H * 0.08` between rows.
- Label size `Math.max(12, W * 0.015)`.
- Five to fifteen steps. Each step shows one thing happening.

## Common shapes of demo

- **Protocol exchange:** `drawBackground` draws the actors and their lifelines; each step sends one message.
- **Algorithm trace:** `drawBackground` draws the array as a row of boxes; steps highlight a comparison, animate a swap, mark an element as settled.
- **State machine:** `drawBackground` draws every state and transition dimmed; each step lights up the current state with `withGlow`.
