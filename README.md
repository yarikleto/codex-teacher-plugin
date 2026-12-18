<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="./docs/cover-compact.webp">
    <img src="./docs/cover.webp" width="100%" alt="Teacher for Codex — A personal tutor in your terminal.">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/yarikleto/codex-teacher-plugin/actions/workflows/tests.yml"><img src="https://github.com/yarikleto/codex-teacher-plugin/actions/workflows/tests.yml/badge.svg?branch=main" alt="Teacher checks"></a>
  <a href="https://github.com/yarikleto/codex-teacher-plugin/releases/latest"><img src="https://img.shields.io/github/v/release/yarikleto/codex-teacher-plugin?label=release&amp;color=2577AF" alt="Latest release"></a>
  <a href="#skills"><img src="https://img.shields.io/badge/skills-17-287B68" alt="17 Codex skills"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-MIT-AD6913" alt="MIT license"></a>
</p>

<p align="center">
  <a href="#install"><b>Install</b></a> &nbsp;·&nbsp;
  <a href="https://yarikleto.github.io/codex-teacher-plugin/"><b>Try a lesson ↗</b></a> &nbsp;·&nbsp;
  <a href="#skills">Skills</a> &nbsp;·&nbsp;
  <a href="./docs/study-guide.md">Study guide</a> &nbsp;·&nbsp;
  <a href="./docs/development.md">Contribute</a>
</p>

**Teacher for Codex** teaches in English, one question at a time. Start with a blank folder or ask about code in your project. Try a small exercise, ask for a hint, then come back tomorrow to review what you found tricky.

## Install

Run these two commands in a terminal with [Codex CLI](https://developers.openai.com/codex/cli) installed.

```sh
codex plugin marketplace add yarikleto/codex-teacher-plugin
codex plugin add teacher@codex-teacher
```

Start a **new Codex session** in your study folder. Paste this prompt or pick **Start learning** from `/skills`.

```text
$teacher:start-learning Teach me Python from scratch. Start with one small example.
```

> **Teacher** · In Python, `apples = 3` gives the name `apples` to the value `3`.
> If the next line says `apples = 5`, what will `print(apples)` show?

<details>
<summary><b>Check your answer</b></summary>

Python prints `5`. The second assignment changes which value the name refers to.
What would you change if you wanted to add five apples to the original three?

</details>

<details>
<summary>Requirements, ZIP installation and optional reminders</summary>

Use a Codex CLI version with `codex plugin add`. We test with **0.179.0**.
For local progress, flashcard exports and review reminders, use **Python 3.9+**
on macOS or Linux. No extra Python packages are needed. Chat-only lessons work
without Python.

To install from a local copy, unpack the **[marketplace ZIP](https://github.com/yarikleto/codex-teacher-plugin/releases/latest)** and open the directory containing `.agents/` and `plugins/`.

```sh
codex plugin marketplace add .
codex plugin add teacher@codex-teacher
```

Keep this directory in place as the marketplace source. Start a new Codex session after installation.

To see review counts when you start a session, inspect the optional [startup hook](plugins/teacher/hooks/hooks.json) in `/hooks`. Trust it only if you want it to run. You can always ask “What’s due?” during a lesson.

</details>

## Try a lesson

**Can you find 31 in three comparisons?** Watch the search range shrink each time you rule out part of the sorted list.

<a href="https://yarikleto.github.io/codex-teacher-plugin/">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="./docs/lesson-preview.png">
    <img width="100%" src="./docs/binary-search.webp" alt="Binary search compares 31 with 24, then 36, then 31. Open the interactive lesson.">
  </picture>
</a>

<p align="center">
  <a href="https://yarikleto.github.io/codex-teacher-plugin/"><b>Play the interactive lesson ↗</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/yarikleto/codex-teacher-plugin/releases/latest/download/binary-search.html">Download for offline use</a>
</p>

Use <kbd>←</kbd> and <kbd>→</kbd> to step through the lesson, <kbd>Space</kbd> to play or pause, and <kbd>R</kbd> to start over. Ask Teacher to make a lesson like this for your own topic. Each lesson fits in a single HTML file.

## Skills

Use plain English once you’ve started. Teacher picks from [17 skills](plugins/teacher/skills) as you go.

| When you want to… | Try saying |
| --- | --- |
| Understand a concept | “Show me how a database index works using a phone book.” |
| Practice on real code | “Give me a five-minute exercise using a function in this project. Wait for my attempt.” |
| Find a gap | “Let me explain recursion to you. Tell me what I missed.” |
| See how it works | “Draw the request flow here, then make an editable Excalidraw diagram.” |
| Remember it later | “Make flashcards from my mistakes and export them for Anki.” |
| Pick up where you left off | “What’s due today? Quiz me one question at a time.” |

[Explore all 17 skills and prompts →](docs/study-guide.md#skill-directory)

## Progress and privacy

A new topic comes up for review tomorrow. Strong quiz results stretch the interval. A missed concept comes back sooner. Ask **“How am I doing?”** for a breakdown, or **“I’m done for today”** for a recap and a next step.

- **Local records** live in `.codex-teacher/`, ignored by Git. Exports in `docs/` can be committed, so check them before sharing.
- **Your conversation** can include progress that Codex reads. The local Python helpers make no network requests.
- **Chat only** is available at any time. Say “Teach me without saving anything.” Regular coding requests leave study records alone.

[Review schedule, backups and privacy](docs/study-guide.md#progress-and-review) · [Pause or uninstall](docs/study-guide.md#pause-or-remove)

## Contributing

Found a confusing lesson or a bug? [Open an issue](https://github.com/yarikleto/codex-teacher-plugin/issues/new) with the prompt, expected result and what happened. Remove personal notes and private code first.

[Development and tests](docs/development.md) · [Progress API](plugins/teacher/references/progress.md) · [Tutoring guide](plugins/teacher/references/tutor.md)

---

Adapted for Codex from Yaroslav’s [Teacher 2.0.0](https://github.com/yarikleto/claude-teacher-plugin/tree/b6267df2f40c9d65528deaa32aac384735af6168). Released under the [MIT license](LICENSE).
