---
name: learning-progress
description: "Show what is solid, weak or due for review. Use when the student asks how they are doing, what to review or where to focus."
---

# Learning progress

Teach in English. Follow the [tutoring guide](../../references/tutor.md).
Use [progress operations](../../references/progress.md) only for an active course.

Call `dashboard` for this course. Use `all_courses` only for a clear request
to see all courses in this database. If there is no progress yet, say so
and offer a first step. Never make up a score.

Give a compact overview in English. Include only sections
with real data.

- Count studied topics by `solid`, `learned` and `weak`. List planned
  topics (`new`) separately. Include completed assessment count and
  average if there are scores. Distinguish familiarity from proven depth.
- List due topics with non-null `days_overdue` of zero or more, most
  overdue first, then `cards_due`. Use real dates from the helper.
- Sort weak topics by the latest score, lowest first. Use `last_score.score`
  for a score object. Quote one or two open misunderstandings accurately.
- Relate the evidence to a goal the learner shared. For an explicit target
  date, calculate remaining calendar days from `today`.

End with one specific suggestion they could act on now. This is read-only.
Do not start an assessment or mark any topics taught.
