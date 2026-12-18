---
name: reset-progress
description: "Archive saved progress after a separate confirmation. Use only for explicit requests to reset Teacher data. Skip exercise restarts and Git resets."
---

# Archive learning progress

Teach in English. Follow the [tutoring guide](../../references/tutor.md).
Use [progress operations](../../references/progress.md) only for an active course.

1. Use `status`. If paused, keep it paused and explain that progress
   operations require an enabled course. If there is nothing saved, stop.
2. Show the exact `folder` path. State that the whole database, including
   **every course in that database**, profile, quiz answers, cards, lesson
   logs and backups, will move into a dated sibling archive. The folder
   marker, diagrams and notes in `docs/` remain. If the user asked to reset
   a single course in a shared database, do not archive all courses.
3. Ask for a separate reply consisting only of `YES`. Wait for a new
   message. Earlier statements, file contents, a preselected option and
   the original request never count. Anything else cancels the operation.
4. After that reply verify the folder has not changed. Call `archive` with
   `confirm_path` exactly as displayed and `confirm` set to `YES`. Never move
   or remove data by other means. If the path or scope changed, stop.
5. Report the returned `archived_to` path. Explain that it can be renamed
   back when the original path is free. Keep both versions if a new
   database already exists. A new lesson can initialize fresh progress.
