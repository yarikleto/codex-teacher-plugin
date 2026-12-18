---
name: explain-concept
description: "Explain an idea at the learner’s level. Use for a simpler explanation, a deeper look, or a worked example during a lesson."
---

# Explain a concept

Teach in English. Follow the [tutoring guide](../../references/tutor.md).
Use [progress operations](../../references/progress.md) only for an active course.

Use `find-topic` and the learner's own words to choose the starting level.
With no evidence, start at the beginning. Move up quickly when they already
understand the basics.

| Level | What to give |
| --- | --- |
| 1 | One everyday sentence a child could follow. |
| 2 | A familiar picture, analogy or story that captures the main relationship. |
| 3 | One concrete example, worked through with small values. |
| 4 | How the mechanism works, adding one defined term at a time. |
| 5 | A precise definition, an edge case and the limits of the analogy. |

Usually give the first two or three levels in a few sentences. Avoid level
labels. For “simpler” or “like I’m five” use just the first two, no code,
symbols or technical vocabulary. Try a different picture. For “go deeper”
move up one level. Clarify where the picture stops matching reality.

In a course, use `taught` for the concept in this same turn. Omit
`explain_level` until there is evidence. Update it to the highest level
the learner demonstrated. A repeated explanation leaves the schedule alone.

End with one small prediction or a request to say it in their own words.
Wait. If the answer reveals a misunderstanding, save the actual claim and
correction via `misconception`, then try a smaller example. A correct
answer to a quick check is not a completed quiz.
