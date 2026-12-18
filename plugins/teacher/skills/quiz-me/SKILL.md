---
name: quiz-me
description: "Quiz the learner one question at a time. Use for a knowledge check or an agreed review of a studied topic."
---

# Quiz me

Teach in English. Follow the [tutoring guide](../../references/tutor.md).
Use [progress operations](../../references/progress.md) only for an active course.

## Choose and prepare

For a named topic, use `find-topic`. Otherwise use `status` and prefer the
most overdue topic, then a weak topic, then a recently studied one. Quiz
only material taught here (`weak`, `learned`, `solid`) or explicitly identified
by the student as already studied for a chat-only quiz. If the requested
topic is new, offer a short explanation before testing it. Never mark
something taught just to open a quiz.

Call `start-assessment` with `kind` set to `quiz` and the saved topic slug
once. Keep its ID across turns. Use its open misconceptions first. Prepare
five questions by default, or the requested number. Check the answers before
asking. Mix prediction, application and short explanations. Use their project
where that adds insight.

## Ask and adapt

- Ask **one** question and wait. For multiple choice give four neutral,
  clearly labeled options in chat. Vary the correct position. Accept free
  text and equivalents. Never display the answer or later questions early.
- After an answer say what was right and why, or identify the exact step
  that went wrong. Show the running score. When reasoning matters, ask
  “Why?” in place of the next question. Give a hint on request.
- After two easy wins increase the challenge. After two misses give a
  smaller case. Do not count setup or tooling failures as wrong answers.
- If they stop early, report only the answered portion and leave the
  assessment unfinished.

## Finish once

After the final answer call `finish-assessment` with the same `id` and
`questions`. For example, an item can be
`{"question":"2 + 1?","student_answer":"3","correct_answer":"3","correct":true}`.
Include new `misconceptions`, demonstrated `resolved` IDs and `depth_shown`
when supported. Do not log the same mistakes separately.

Report the score, one strength, one thing to work on and the returned
`topic.next_review`. Never claim a date was saved without a successful
result. Respect the end of the lesson.
