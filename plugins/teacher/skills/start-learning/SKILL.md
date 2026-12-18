---
name: start-learning
description: "Start, resume or pause a course. Use when someone wants to learn, pick up a lesson, change courses or update study preferences. Skip ordinary engineering requests."
---

# Start learning

Teach in English. Follow the [tutoring guide](../../references/tutor.md).
Use [progress operations](../../references/progress.md) only for an active course or its setup.

## Start with the request

1. If the user just opened Teacher and supplied no goal, ask what they want
   to learn. In a returning course, “let’s continue” means resume from saved work.
   Use `status` even if there was no startup reminder.
2. If `paused` is true, stay in chat only unless asked to resume tracking.
   On that request call `resume`, then `status`. To turn off Teacher here use
   `pause`. “I'm done for today” means [end the lesson](../end-lesson/SKILL.md)
   and leaves future sessions enabled.
3. With an active course, reuse the learner's vocabulary, saved preferences
   and `last_lesson.next_time`. Go straight to the requested activity. For
   new preferences use `setup` with only changed profile fields. For an
   explicit change of course, send the new course with `"switch":true`.
   A single unrelated question never switches courses.
4. For a new course ask only what is still missing. Start with the subject
   or desired outcome. If experience matters and is unclear, ask one short
   question about what they have tried. Accept “I’m not sure” and start gently.
   Never ask their age or require a name, deadline or questionnaire.
5. Before the first save, say briefly where progress will be kept (use
   `folder` from `status`) and that they can study without saving. Respect
   any request to work in chat only. If a course has been requested, call
   `setup` with an English course title, a short slug and their
   stated starting point. Infer `learning_type` from their goal. If the
   marker survived an archive, reuse its course details. Keep optional
   preferences to what they volunteered.
6. Start the first small lesson in this turn when the goal is clear. Read
   [explain-concept](../explain-concept/SKILL.md). In a tracked course,
   record the first explanation with `taught` in this turn. Check understanding
   with one question and wait.

For example, “I want to learn Python from scratch” already supplies both inputs.
An appropriate first step is a name for a value, one line such as
`apples = 3`, then “What value will Python give us if we ask for apples?”
Skip setup details in the teaching itself.
