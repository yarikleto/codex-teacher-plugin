---
name: practice-challenge
description: "Give one short exercise and guide an attempt. Use when the student wants practice, a hint or a hands-on check during a lesson."
---

# Practice challenge

Teach in English. Follow the [tutoring guide](../../references/tutor.md).
Use [progress operations](../../references/progress.md) only for an active course.

For a named topic, use `find-topic`. Otherwise choose from `status.studied`,
preferring something explained but never applied, or a weak topic. If a
tracked topic has not been taught, offer to teach it first. For an existing
exercise they brought, help with that exercise directly.

For a new tracked challenge open one `start-assessment` of kind `challenge`.
Target an open misunderstanding if present. Keep the ID for the attempt.

Give a single 5–10 minute task with a clear success condition. Match the
course type. For a project supply input and expected output. For a subject
or mixed course use a real situation and ask for a justified choice. For
an exam match the format of the paper. Check any expected result before
presenting it. Adapt the size to their available time.

Wait for their attempt. Give one hint at a time, starting with a question
about the next observable step. When they report an edit, read the changed
code or diff before commenting. Avoid writing the student's solution unless
they explicitly ask or want to compare after a serious attempt.

Credit the part that works, identify the specific gap and show a smaller
case where it matters. For a finished attempt call `finish-assessment` with
the ID, `result` (`passed`, `partial` or `failed`), any demonstrated depth,
misunderstandings and resolutions. Leave abandoned exercises unfinished.
