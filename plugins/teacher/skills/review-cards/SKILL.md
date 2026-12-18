---
name: review-cards
description: "Run a short spaced recall session. Use for a warm-up or due study cards. Skip code reviews."
---

# Review cards

Teach in English. Follow the [tutoring guide](../../references/tutor.md).
Use [progress operations](../../references/progress.md) only for an active course.

Use `due-cards` with `limit` 10. For a named topic resolve it first and
send its slug as `topic`. Prefer the longest overdue cards. If there are
none, check `topics_without_cards`. Offer to create three to five cards
for a taught topic, starting with an open misunderstanding. Add them with
`add-cards` and reload `due-cards`. If all cards are scheduled for later,
give `next_due` and offer an overdue topic quiz or a new idea.

For each card, show only its front and wait for recall. After their attempt
reveal the back and compare in one sentence. Ask the learner to rate their
own recall in English. Accept the corresponding word or number.

| Choice | Grade | Next interval |
| --- | --- | --- |
| 1 · Forgot | `again` | Tomorrow |
| 2 · Hard | `hard` | Unchanged |
| 3 · Good | `good` | Double |
| 4 · Easy | `easy` | Quadruple |

Call `grade-card` once with the card's `topic`, its `id` as `card` and the
chosen `grade`. Do not infer the grade from correctness. If they skip
the grade, leave the card alone. A second miss on the same idea calls
for a different explanation before more cards.

Stop when requested or after about five minutes. Summarize how many cards
they reviewed and the next date, using a fresh `due-cards` result. Card
review does not change topic mastery.
