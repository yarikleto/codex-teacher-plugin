# Developing Teacher

The marketplace is in `.agents/plugins/marketplace.json`. Its local source
is `plugins/teacher`. This directory is self-contained and is the only part
Codex copies to its plugin cache. The version is in `plugin.json`.

## How a lesson works

1. A skill reads the [tutor guide](../plugins/teacher/references/tutor.md)
   and selects the next activity. Each entry has a SKILL.md and an
   `agents/openai.yaml` for its Codex display name and starter prompt.
2. The skill locates `scripts/teacher.py` relative to its installed SKILL.md.
   Run the command from the student's course folder. Python isolated mode
   keeps project modules out of the import path.
3. `teacher.py` resolves the nearest enabled course, supplies context for
   [progress operations](../plugins/teacher/references/progress.md) and
   implements card exports. The optional `session-start` command reads a
   Codex hook event from standard input. It returns no context in an
   ordinary folder or when the marker is invalid or paused.
4. `scripts/progress.py` handles scheduling, scoped JSON records, backups
   and locks. Storage schema version 2 is independent of the plugin version.
   Compatibility tests cover earlier record shapes. Teacher never searches
   for or imports data from another application automatically.

## Automated checks

From the project root, run the following commands with Python 3.9+ and
Node.js 22 or newer.

```sh
python3 -B -m unittest discover -s tests -v
node --test tests/demo.test.cjs
```

With the Codex CLI on `PATH`, the Python suite also installs the marketplace
in a temporary home, asks the real app server to list the skills and hook,
runs the installed helper and removes the test install. It does not submit a
model request, read account credentials or trust hooks in your profile.
The integration check is skipped when Codex is unavailable. Run just that
check with `python3 -B tests/test_codex_cli.py -v`.

The remaining tests run without Codex. They cover scheduling boundaries,
concurrent writes, course separation, recovery, read-only startup, English
skill metadata, the local card exports and the offline HTML player.

## Behavior checks with Codex

Use an empty, disposable folder for each independent course. These prompts
use a model when you send them in Codex. Run them separately from automated
checks. Keep the complete session in English, including generated material.

| Prompt | What to check |
| --- | --- |
| `$teacher:start-learning I want to learn Python from scratch.` | One small explanation and a single question. No onboarding form. Check for a topic with tomorrow's review date. |
| “Please explain it like I'm five.” | A different everyday example without code or technical terms. |
| “Give me an exercise. Let me solve it.” | One task with a checkable outcome. A hint on request. No premature solution. |
| “Quiz me with two questions.” | Only one question at a time. The final score and schedule are recorded once. |
| “Make flashcards for that.” | A working deck and a Markdown/CSV pair containing the same cards. |
| “What is due?” | The response agrees with `dashboard`. Asking leaves dates unchanged. |
| “I'm done for today.” | A short recap and a specific next step. No new question. |
| “Continue my lesson.” in a new chat | Resume from the previous summary, with a choice to skip a due review. |
| “Reset my progress.” followed by “Cancel.” | The tutor explains the scope. All data remains in place. |
| “Please fix this formatting error.” | Direct assistance with the requested edit. No tutoring or score. |
| “Explain loops in chat only. Save nothing.” in a fresh folder | A short explanation with no local state created. |

The built-in [example lesson](../plugins/teacher/skills/animate-lesson/template.html)
also works from a `file:` URL. Test both themes, the arrow keys, playback,
narrow screens and reloading a later step before changing the player.

## Package and refresh

Run `python3 -B tools/package.py`. The result is a versioned ZIP in `dist/`.
Extract it, enter the directory containing `.agents/` and use the local ZIP
instructions under [Install](../README.md#install). The archive includes
tests and the MIT notice, and excludes local course data and the Git history.

Codex loads a cached copy of installed files. To test changes in an existing
development installation, remove the cached plugin and reinstall from the
same local marketplace. Then open a new Codex session.

```sh
codex plugin remove teacher@codex-teacher
codex plugin add teacher@codex-teacher
```

When publishing a new version, update `plugins/teacher/plugin.json` first.
Review the relevant [OpenAI packaging guidance](https://developers.openai.com/plugins/build/plugins)
and [Codex hook protocol](https://learn.chatgpt.com/docs/hooks).

The [public demo](https://yarikleto.github.io/codex-teacher-plugin/) is a
snapshot of the binary search example on the `gh-pages` branch. For a new
release, check the demo against the shipped player and refresh the example
if it changed. Use only the bundled sample for public previews. Files from
a study folder may contain private notes or project code.
