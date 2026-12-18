---
name: save-progress
description: "Checkpoint a lesson on request. Use when the student wants to save their progress or check what was recorded."
---

# Save learning progress

Teach in English. Follow the [tutoring guide](../../references/tutor.md).
Use [progress operations](../../references/progress.md) only for an active course.

Read `status`. If the user requests a first save in a new folder, use
[start-learning](../start-learning/SKILL.md) with the actual goal and current
level. A question about whether anything is saved only needs a status check.
If paused, leave tracking off until the learner requests a resume.

Check what happened since the last successful save. Use `find-topic` for
an unfamiliar name. Call `taught` for actual explanations, `seen` for passive
activities, `setup` for volunteered preference changes and `misconception`
for a new or resolved misunderstanding. Reuse the original assessment ID
for a completed attempt. Never restart an attempt to create another score.
Keep incomplete work for later.

For a checkpoint, name what is saved in one short sentence. If already
current, say so. If any operation failed, be precise about what remains.
A checkpoint does not end the lesson.
