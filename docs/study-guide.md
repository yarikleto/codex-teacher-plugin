# Study guide

[Install Teacher](../README.md#install) · [Browse skills](#skill-directory) · [Review schedule](#progress-and-review) · [Where your files go](#files-and-privacy) · [Uninstall](#pause-or-remove)

## Your first week

**Day one.** Open Codex in a folder you want to use for study. Tell Teacher what
you want to learn, what you know and how much time you have. A clear goal is
enough to start.

```text
$teacher:start-learning I know spreadsheets but I’m new to SQL. Teach me to group sales by month.
```

Ask for a smaller example, a hint, or an exercise you can solve on your own.
Try “Make three flashcards from what I missed.” Finish with “I'm done for today.”
Teacher can save a recap and a starting point for your next session.

**Tomorrow.** Open the same folder in Codex and say “Let’s continue.” You can
review earlier material, skip a review, or go straight to your own question.
To study without saving a lesson, say “Teach me in chat only. Save nothing.”

**At the end of the week.** Ask “What can I do on my own now? Give me one
challenge that combines two topics.” Ask for a progress report when you finish.

## Skill directory

Use normal questions, select a skill from `/skills` or name a specific skill
with its `$teacher:` prefix. For example, `$teacher:quiz-me Ask me two questions about SQL joins.`

| Skill | Try saying | What happens |
| --- | --- | --- |
| [`start-learning`](../plugins/teacher/skills/start-learning/SKILL.md) | “Teach me SQL from scratch.” | Start a course with one small lesson. |
| [`explain-concept`](../plugins/teacher/skills/explain-concept/SKILL.md) | “Explain recursion more simply.” | Get a familiar analogy and one check for understanding. |
| [`compare-concepts`](../plugins/teacher/skills/compare-concepts/SKILL.md) | “When should I choose a list over a tuple?” | Compare ideas using the same example. |
| [`quiz-me`](../plugins/teacher/skills/quiz-me/SKILL.md) | “Quiz me on loops.” | Answer one question at a time, starting with earlier mistakes. |
| [`practice-challenge`](../plugins/teacher/skills/practice-challenge/SKILL.md) | “Give me a five-minute exercise.” | Work through a challenge with hints as needed. |
| [`teach-back`](../plugins/teacher/skills/teach-back/SKILL.md) | “Let me explain it back to you.” | Get feedback on gaps in your own reasoning. |
| [`make-flashcards`](../plugins/teacher/skills/make-flashcards/SKILL.md) | “Make flashcards for today's lesson.” | Save a review deck and export Markdown and Anki CSV. |
| [`review-cards`](../plugins/teacher/skills/review-cards/SKILL.md) | “Let's review.” | Recall due cards and rate each answer yourself. |
| [`draw-in-chat`](../plugins/teacher/skills/draw-in-chat/SKILL.md) | “Sketch the request flow here.” | See a compact text diagram in chat. |
| [`draw-excalidraw`](../plugins/teacher/skills/draw-excalidraw/SKILL.md) | “Make an editable architecture diagram.” | Open the resulting file in Excalidraw. |
| [`animate-lesson`](../plugins/teacher/skills/animate-lesson/SKILL.md) | “Show me binary search step by step.” | Get an interactive HTML lesson that works offline. |
| [`study-plan`](../plugins/teacher/skills/study-plan/SKILL.md) | “Plan four weeks of interview prep.” | Get a checklist with practice tasks and checked resources when search is available. |
| [`learning-roadmap`](../plugins/teacher/skills/learning-roadmap/SKILL.md) | “Show me the whole learning path.” | See prerequisites, milestones and your current position. |
| [`learning-progress`](../plugins/teacher/skills/learning-progress/SKILL.md) | “How am I doing?” | See what is solid, weak, planned or due. |
| [`save-progress`](../plugins/teacher/skills/save-progress/SKILL.md) | “Save my progress.” | Record anything still missing from the lesson. |
| [`end-lesson`](../plugins/teacher/skills/end-lesson/SKILL.md) | “I'm done for today.” | Get a recap and a starting point for next time. |
| [`reset-progress`](../plugins/teacher/skills/reset-progress/SKILL.md) | “Reset my learning progress.” | Review the affected path and scope before confirming an archive. |

## Interactive lessons

Try [binary search in your browser](https://yarikleto.github.io/codex-teacher-plugin/) or open the
[example file](../plugins/teacher/skills/animate-lesson/template.html) from
the downloaded ZIP. No server or account is needed to play the local file.

| Control | Action |
| --- | --- |
| Left and right arrows | Move backward or forward |
| Space | Play or pause when no button or link is focused |
| R | Start over |
| F | Toggle fullscreen in supporting browsers |
| Numbered steps | Jump to a specific part of the lesson |

A browser that permits local storage remembers the last step on that device.
This setting is separate from your Codex progress.

## Progress and review

An explanation schedules a first review for tomorrow. A plan only adds
topics to the list. Viewing a diagram, reading a second explanation or
stopping a quiz early leaves the review date unchanged.

| Completed quiz, challenge or teach-back | Next interval |
| --- | --- |
| 80–100% | Double the current interval |
| 50% to under 80% | Keep the same interval |
| Below 50% | Review tomorrow and mark the topic weak |

Teacher distinguishes familiarity, practical use and deeper understanding.
An unresolved misunderstanding blocks promotion to solid. A completed
assessment counts once even if Codex retries the save. Cards have a separate
schedule based on your self-rating of Again, Hard, Good or Easy.

## Optional reminders

In Codex CLI, use `/hooks` to inspect the [SessionStart hook](../plugins/teacher/hooks/hooks.json).
Trust it if you want review counts available at the start of new sessions.
It stays silent outside enabled learning folders. With the hook disabled,
the skills load progress when you ask for a lesson. See OpenAI’s
[hook review guide](https://learn.chatgpt.com/docs/hooks#review-and-trust-hooks).

## Files and privacy

Each course uses a local folder by default. You can work from its subfolders.
A nested Git repository starts a separate search for an active course.

```text
your-course/
├── .codex-teacher/
│   ├── .gitignore        keeps local course data out of normal Git adds
│   ├── course.json       active course and pause setting
│   └── progress/
│       ├── student.json  preferences and courses
│       ├── dashboard.json
│       ├── topics/       explanations, gaps and review dates
│       ├── quizzes/      questions, answers and scores
│       ├── cards/        recall decks
│       ├── sessions/     daily activity logs
│       └── backups/      earlier versions of changed records
└── docs/                 exported lessons, diagrams, plans and cards
```

- The [helper](../plugins/teacher/scripts/teacher.py) and
  [storage code](../plugins/teacher/scripts/progress.py) use Python's standard
  library. They make no network requests. Codex processes the lesson and
  retrieved records as part of the conversation. Codex may use web search
  to verify facts or find study resources.
- The startup hook returns fixed instructions and counts. It does not copy
  names, answers or notes into startup instructions. Setup leaves your
  `AGENTS.md` and Codex permission settings alone.
- The records are readable local files. Keep the folder private. Exports
  under `docs/` can be tracked by Git. Check their contents before sharing.
- To share a profile across learning folders, set `CODEX_TEACHER_DB` to an
  absolute path to a dedicated, writable database directory **before
  starting the first course**. Use a distinct course slug for each subject.
  Keep that setting consistent across sessions. An external directory may
  need write access under your Codex sandbox policy.
- The helper keeps a daily copy of each changed record for up to 30 backup
  dates. A reset requires a separate `YES` reply and archives the whole
  selected database, including all courses sharing it. The course marker,
  lesson files and existing archives stay in place.

## Update Teacher

If you installed from GitHub, refresh the marketplace and replace the cached
copy of Teacher. Run these commands in a terminal and start a new Codex
session afterward. Your course files stay in the study folder.

```sh
codex plugin marketplace upgrade codex-teacher
codex plugin remove teacher@codex-teacher
codex plugin add teacher@codex-teacher
```

For a ZIP install, [remove the old marketplace](#pause-or-remove), unpack
the new release and repeat the [local install](../README.md#install).

## Pause or remove

Say “Pause Teacher in this folder” or “Resume Teacher in this folder”. For
a normal coding request, Teacher's instructions leave tutoring and progress
tracking out of the task.

To uninstall, run the following in a terminal.

```sh
codex plugin remove teacher@codex-teacher
codex plugin marketplace remove codex-teacher
```

Uninstalling leaves study records and exported files intact.
