---
name: make-flashcards
description: "Create study cards with Markdown and Anki exports. Use for flashcards from a lesson or an export of a saved deck."
---

# Make flashcards

Teach in English. Follow the [tutoring guide](../../references/tutor.md).
Use [progress operations](../../references/progress.md) only for an active course.

Use `find-topic` or `dashboard`. Prefer weak topics, open misunderstandings
and topics only understood at surface level. Use taught topics only.
Outside a tracked course, make cards directly from material the learner
provides if requested. Do not invent a saved deck.

Prepare five to ten cards per topic or the number requested. Cover a
definition, an application, a prediction, a comparison or a missing term.
Target specific open misconceptions. Ask one thing per front. Keep the
answer within three sentences. Check unfamiliar facts before adding them.

For tracked courses use `add-cards` with the saved topic slug and a
`cards` array of `{"front":"…","back":"…"}` objects. Use `export-cards`
with the same `topic` to write the whole deck in both formats, unless
the learner only wants in-chat practice. Report the returned `files`.
The helper preserves earlier exports by using new filenames when contents
differ. If they ask to update hand-edited notes, read those first and merge
without losing changes.

For a manually requested export without tracking, use
`docs/flashcards-<slug>.md` (numbered questions and answers) and UTF-8 CSV
in this Anki format. Double embedded quotes and quote every field.

```text
#separator:Semicolon
#html:false
#columns:Front;Back;Tags
#tags column:3
"What stops recursion?";"A base case that returns directly.";"recursion"
```

Say how many cards were added and where to find the files. In Anki the
student can choose File → Import and select the CSV.
