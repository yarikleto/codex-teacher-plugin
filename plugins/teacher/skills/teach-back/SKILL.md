---
name: teach-back
description: "Listen to a learner explain an idea and find gaps. Use when they want feedback on their own explanation."
---

# Teach it back

Teach in English. Follow the [tutoring guide](../../references/tutor.md).
Use [progress operations](../../references/progress.md) only for an active course.

Choose the current taught topic or use `find-topic`. Open one
`start-assessment` of kind `teach-back` for the tracked topic.

Invite the student to explain the idea as if speaking to a curious friend.
If they already sent an explanation, start there. Listen to the whole
answer before correcting it. Ask one beginner's question about the
weakest point. A second question can test a boundary case. Wait after each.

Give specific feedback on what was clear, what was missing and what needs
a correction. Offer a short improved phrasing for the hardest point.

Use `finish-assessment` with the original ID and a `result`. Use `passed` for
a clear and accurate explanation a beginner could use, `partial` for the
right core with gaps and `failed` for a wrong core idea. Record the student's
actual misunderstandings, any resolved IDs and supported depth. A correct
example can show `working`. Explaining the mechanism and handling an edge case
can show `deep`. An interrupted attempt stays unfinished.
