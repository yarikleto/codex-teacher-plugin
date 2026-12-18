# Course and progress operations

Use [teacher.py](../scripts/teacher.py) from this installed plugin. Resolve its
absolute path from this guide or from `../../scripts/teacher.py` relative to
the selected SKILL.md. Never run a similarly named file from the student's
project. Keep the working directory in the course. A hook is optional.

## Calling the helper

Replace the example path with the actual installed path. Quote it for the
current shell. For empty requests use `'{}'`. For data, prefer a quoted
here-document on macOS and Linux so apostrophes, dollar signs and quotes in
answers stay literal. Encode values as JSON, including newlines inside strings.

```bash
python3 -I -B '/path/to/teacher/scripts/teacher.py' status '{}'
```

```bash
python3 -I -B '/path/to/teacher/scripts/teacher.py' setup <<'TEACHER_JSON'
{"course":{"slug":"python","title":"Python basics","starting_point":"from scratch"},"learning_type":"subject"}
TEACHER_JSON
```

```bash
python3 -I -B '/path/to/teacher/scripts/teacher.py' taught <<'TEACHER_JSON'
{"name":"Recursion","aliases":["recursive calls"],"notes":"Nested boxes example"}
TEACHER_JSON
```

The helper also accepts JSON as a single literal argument. Append `--dry-run`
to preview writes. Never put student text outside the JSON. A request returns
one JSON object. Only a successful write with `"ok":true` counts. If a lock
times out, retry the same operation once. For an invalid request, correct the
fields. On a failed or refused write, explain what was not saved, preserve
existing files and continue the lesson in chat if possible. Do the same when
Python is unavailable. Do not install tools, change security settings, switch
databases, edit progress by hand or claim success after a dry run.

The helper supplies the active course and uses `CODEX_THREAD_ID` or
`CODEX_SESSION_ID` when available. Outside Codex, pass a stable short `session`
string for the conversation, especially to `end-session`. Do not invent
assessment, card or misconception IDs. Use the ones in the results.

## Operations

| Operation | Request and result |
| --- | --- |
| `status` | `{}`. Check `paused`, `set_up`, `workspace`, `folder`. Active courses include student preferences, `current_topic`, `last_lesson`, `studied` (up to 200), `due_for_review`, `weak`, `cards_due` and `total_due`. |
| `setup` | First time, send `course` with `slug` (lowercase ASCII words or digits joined by hyphens), `title` and optional `starting_point`. Optional `learning_type` is `subject`, `project`, `exam-prep` or `mixed`. To change course on request, include `"switch":true`. Later send just `profile` to update preferences. |
| `pause`, `resume` | `{}`. Disable or re-enable Teacher in this folder on request. |
| `find-topic` | `query`. Check `exact` then `similar`. Reuse the saved name and slug for the same idea. |
| `taught` | `name`. Optional `slug`, `explain_level` (1–5), `aliases`, `prerequisites`, `related_topics` (lists of strings) and `notes`. Automatic slugs support Unicode titles. Returned `topic.slug` is authoritative. |
| `plan-topics` | `topics` array of objects with `name` and optional `slug`, `prerequisites`, `related_topics`. Check `added` and `unreadable_files_left_alone`. |
| `start-assessment` | `topic` (saved slug), `kind` (`quiz`, `challenge` or `teach-back`). Keep `id` and `topic.open_misconceptions`. |
| `finish-assessment` | `id` and either `questions` (each with `question`, `student_answer`, `correct_answer`, Boolean `correct`), `score` (0–100) or `result` (`passed`, `partial`, `failed`). Optional `misconceptions` (each `said` and `correction`), `resolved` (IDs), `depth_shown` (`working` or `deep`) and `notes`. |
| `misconception` | Outside assessments. `topic` with `add` (objects with `said` and `correction`) and/or `resolve` (IDs). |
| `seen` | `activity`, optional `topics` list of known slugs and `file`. Records an activity without moving any review. |
| `add-cards` | `topic` and `cards`, each with `front` and `back`. Repeated fronts are skipped. |
| `export-cards` | `topic`. Exports the full deck as Markdown and Anki CSV in the course's `docs/` directory and records the activity. Returns `files` and `count`. |
| `due-cards` | Optional `limit` and `topic` slug. Returns `cards`, `total_due`, `next_due` and `topics_without_cards`. |
| `grade-card` | `topic`, `card` (ID), `grade` (`again`, `hard`, `good` or `easy`). |
| `dashboard` | `{}` returns course topics and assessment totals. Only send `{"all_courses":true}` if asked about all courses in this database. |
| `end-session` | `summary` and `next_time`. Saved once per session, day and course. |
| `archive` | Only via [reset-progress](../skills/reset-progress/SKILL.md), after a separate typed confirmation. |

Profile fields `name` and `teacher_persona` take strings. `known_subjects`,
`learning_style`, `frustrations`, `goals` and `interests` take lists of strings.
Updates replace only the keys supplied. Preserve existing items in lists
unless the student asks to remove them.

## Evidence

- In an active course, look up an unfamiliar topic first. Record real
  explanations with `taught` before the turn ends. The first schedules tomorrow.
  Show a demonstrated level only after the student has responded. Listing an
  idea, drawing it or seeing code in a project does not establish knowledge.
- Assess only taught topics. Keep a single ID until the end. An interrupted
  exercise stays open. Completion applies once. At 80% and up the interval
  doubles, under 50% it returns to one day, in between it stays the same.
- Use `working` for correct application and `deep` for explaining why and
  handling a boundary case. Capture misunderstandings in the student's own
  words. Resolve only after clear evidence. Avoid duplicate entries on retries.
- Cards are scheduled independently by the student's self-grade.
- Default data lives in `.codex-teacher/progress/`. Exports go in the course's
  `docs/` unless another path was requested. Read existing files first, preserve
  the student's changes, and avoid following links out of the workspace.
