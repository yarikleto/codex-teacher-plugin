"""Codex entry point. Run from the student's folder, never the plugin cache.

python3 -I -B /path/to/teacher.py OPERATION [JSON] [--dry-run]
With no JSON argument, read a single JSON object from standard input.
The optional SessionStart hook calls this file with the session-start argument.
"""
import csv
import io
import json
import os
from pathlib import Path
import re
import sys

# Isolated mode ignores the working directory, PYTHONPATH and user packages.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import progress  # noqa: E402

MARKER = "course.json"
STATE = ".codex-teacher"
TYPES = ("project", "subject", "exam-prep", "mixed")


def learning_root(cwd):
    """Use the nearest course, stopping at a nested repository or home boundary."""
    start = Path(cwd).resolve(strict=True)
    if not start.is_dir():
        raise progress.Refused("Open a learning folder first.")
    home = Path.home().resolve()
    for directory in (start, *start.parents):
        state = directory / STATE
        if state.is_symlink() or (state.exists() and not state.is_dir()):
            raise progress.Refused(f"Expected a private directory at {state}.")
        if state.exists():
            return directory
        if (directory / ".git").exists() or directory == home:
            break
    return start


def workspace(cwd):
    root = learning_root(cwd)
    state = progress.Database(str(root / STATE), dry_run=True)
    marker = state.read(MARKER)
    shared = os.environ.get("CODEX_TEACHER_DB")
    folder = progress.checked_folder(shared or root / STATE / "progress")
    if shared and os.path.realpath(folder) == state.folder:
        raise progress.Refused("Use a dedicated shared database separate from the course settings.")
    if marker is not None:
        if (marker.get("version") != 1 or not isinstance(marker.get("enabled"), bool)
                or marker.get("learning_type") not in TYPES):
            raise progress.Refused("Could not recognize .codex-teacher/course.json. Leave this file untouched.")
        progress.new_slug(marker.get("course"), "course id")
        if marker.get("shared_folder") != (os.path.realpath(folder) if shared else None):
            raise progress.Refused("CODEX_TEACHER_DB has changed. Restore this course's original setting.")
    return state, marker, folder


def protect_state(state):
    """Ignore even the first record in a Git worktree. Leave existing rules intact."""
    os.makedirs(state.folder, mode=0o700, exist_ok=True)
    path = Path(state.full_path(".gitignore"))
    try:
        with path.open("x", encoding="utf-8") as stream:
            stream.write("*\n")
    except FileExistsError:
        if path.read_text(encoding="utf-8").strip() != "*":
            raise progress.Refused("Check .codex-teacher/.gitignore. Expected a single * to protect progress.")


def setup(state, marker, folder, request, dry_run):
    """Register a course only after validating the complete request."""
    course = progress.an_object(request, "course")
    if not marker and not course:
        raise progress.Refused('The first lesson needs a "course" with a slug and title.')
    config = dict(marker or {
        "version": 1, "enabled": True, "initialized": str(state.today), "learning_type": "subject"
    })
    if course:
        slug = progress.new_slug(course.get("slug"), "course id")
        if marker and marker["course"] != slug and request.get("switch") is not True:
            raise progress.Refused("A course is already active. Switch only when the student asks to.")
        config["course"] = slug
        config["title"] = progress.text(course, "title")
    if os.environ.get("CODEX_TEACHER_DB"):
        config["shared_folder"] = os.path.realpath(folder)
    if "learning_type" in request:
        if request["learning_type"] not in TYPES:
            raise progress.Refused(f"learning_type must be one of {', '.join(TYPES)}.")
        config["learning_type"] = request["learning_type"]

    if Path(folder).is_dir() and not (Path(folder) / "student.json").is_file():
        if any(path.name not in (".lock", ".DS_Store") for path in Path(folder).iterdir()):
            raise progress.Refused("Choose an empty folder or an existing Teacher database. No profile was found.")
    if not dry_run:
        progress.execute(folder, "setup", request, dry_run=True)
        protect_state(state)
    answer = progress.execute(folder, "setup", request, dry_run)
    if config != marker and not dry_run:
        try:
            state.replace_file(MARKER, config)
        except OSError as error:
            raise progress.Refused(f"Progress was saved, but course setup stopped at {MARKER}: {error}") from error
    return {**answer, "folder": folder, "workspace": config}


def export_cards(root, folder, request, dry_run):
    """Write an Anki and Markdown pair. Never replace the learner's own files."""
    db = progress.Database(folder, dry_run=True)
    slug, topic = progress.load_topic(db, request.get("topic"), request["course"])
    progress.new_slug(slug)
    cards = progress.deck_cards(db.read(f"cards/{slug}.json", default={}))
    if not cards:
        raise progress.Refused("There are no saved cards for this topic.")

    def plain(value):
        # A card might contain an HTML tag, image link, or Markdown syntax.
        return re.sub(r"([\\\[\]<>*_~|#\x60])", r"\\\1", " ".join(value.splitlines()))

    markdown = [f"# {plain(progress.text(topic, 'name'))}\n"]
    anki = io.StringIO(newline="")
    anki.write("#separator:Semicolon\n#html:false\n#columns:Front;Back;Tags\n#tags column:3\n")
    writer = csv.writer(anki, delimiter=";", quoting=csv.QUOTE_ALL, lineterminator="\n")
    for number, card in enumerate(cards, 1):
        front = progress.text(card, "front")
        back = progress.text(card, "back")
        markdown.append(f"## {number}. {plain(front)}\n\n{plain(back)}\n")
        writer.writerow([front, back, slug])
    contents = ["\n".join(markdown).encode("utf-8"), anki.getvalue().encode("utf-8")]
    docs = root / "docs"
    if docs.is_symlink() or (docs.exists() and not docs.is_dir()):
        raise progress.Refused("Choose a regular docs directory for card exports.")
    for index in range(1, 101):
        suffix = "" if index == 1 else f"-{index}"
        paths = [docs / f"flashcards-{slug}{suffix}.{ext}" for ext in ("md", "csv")]
        if any(path.is_symlink() for path in paths):
            continue
        if all(path.is_file() and path.read_bytes() == content for path, content in zip(paths, contents)):
            break  # Already exported.
        if any(path.exists() for path in paths):
            continue
        if not dry_run:
            docs.mkdir(exist_ok=True)
            for path, content in zip(paths, contents):
                with path.open("xb") as stream:
                    stream.write(content)
        break
    else:
        raise progress.Refused("No available filename for this export.")
    result = {"count": len(cards), "would_export" if dry_run else "files": [str(path) for path in paths]}
    if not dry_run:
        try:
            progress.execute(folder, "seen", {
                "activity": "flashcards", "file": str(paths[0].relative_to(root)),
                "topics": [slug], "course": request["course"], "session": request.get("session"),
            })
        except (OSError, progress.Refused) as problem:
            result["warnings"] = [f"The files were exported but the activity was not recorded: {problem}"]
    return result


def run(cwd, operation, request, dry_run=False):
    state, marker, folder = workspace(cwd)
    if operation in ("pause", "resume"):
        if not marker:
            raise progress.Refused("This is not a learning folder.")
        enabled = operation == "resume"
        if marker["enabled"] != enabled and not dry_run:
            state.replace_file(MARKER, {**marker, "enabled": enabled})
        return {"would_enable" if dry_run else "enabled": enabled}

    if operation == "status" and (not marker or not marker["enabled"]):
        return {"set_up": False, "folder": folder, "paused": bool(marker), "workspace": marker}
    if marker and not marker["enabled"]:
        raise progress.Refused("Teacher is paused in this folder.")
    if "session" not in request:
        session = os.getenv("CODEX_THREAD_ID") or os.getenv("CODEX_SESSION_ID")
        if session:
            request["session"] = session
    if operation == "setup":
        return setup(state, marker, folder, request, dry_run)
    if not marker:
        raise progress.Refused("No active course here. Use setup to start a course.")
    if request.get("course", marker["course"]) != marker["course"]:
        raise progress.Refused("Use the active course in this folder.")
    request["course"] = marker["course"]
    if operation == "export-cards":
        return export_cards(Path(state.folder).parent, folder, request, dry_run)
    if operation == "dashboard" and request.get("all_courses") is True:
        del request["course"]
    result = progress.execute(folder, operation, request, dry_run)
    if operation == "status":
        result.update(workspace=marker, paused=False)
    return result


def session_start(payload):
    """Read-only, fail quiet. Only fixed text and counts reach developer context."""
    if not isinstance(payload, dict) or payload.get("hook_event_name") != "SessionStart":
        return None
    cwd = payload.get("cwd")
    if not isinstance(cwd, str) or not os.path.isabs(cwd):
        return None
    _, marker, folder = workspace(cwd)
    if not marker or not marker["enabled"]:
        return None
    status = progress.execute(folder, "status", {"course": marker["course"]})
    if not status["set_up"]:
        return None
    context = (
        "Teacher is enabled in this learning folder. For a lesson or study request, "
        "teach in English, use teacher:start-learning or the relevant Teacher skill and load status. "
        "For other tasks help normally, without teaching or recording progress. "
        f"Topics studied here: {status['studied_topics']}. Weak topics: {status['total_weak']}. "
        f"Topics due: {status['total_due']}. "
        f"Cards due: {status['cards_due']}. Reviews due in other courses: {status['due_in_other_courses']}."
    )
    if payload.get("source") == "startup":
        context += " Offer any due review once, and respect the learner's current request."
    else:
        context += " Continue the conversation without a new greeting or restarting the lesson."
    return {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": context}}


def reject_constant(value):
    raise progress.Refused(f"Invalid JSON number: {value}")


def main(arguments, handler=run):
    if arguments == ["session-start"]:
        try:
            result = session_start(json.load(sys.stdin))
            if result:
                print(json.dumps(result))
        except (OSError, ValueError, TypeError, RecursionError, RuntimeError, progress.Refused):
            pass  # A damaged course must never prevent Codex from starting.
        return 0
    try:
        dry_run = "--dry-run" in arguments
        values = [item for item in arguments if item != "--dry-run"]
        if not 1 <= len(values) <= 2:
            raise progress.Refused("Usage: teacher.py OPERATION [REQUEST-JSON] [--dry-run]")
        raw = values[1] if len(values) == 2 else ("" if sys.stdin.isatty() else sys.stdin.read())
        request = json.loads(raw or "{}", parse_constant=reject_constant)
        if not isinstance(request, dict):
            raise progress.Refused("The request must be one JSON object.")
        result = handler(Path.cwd(), values[0], request, dry_run)
        print(json.dumps({"ok": True, **result}, ensure_ascii=False, allow_nan=False))
        return 0
    except (progress.Refused, OSError, ValueError, TypeError, OverflowError, RecursionError) as error:
        print(json.dumps({"ok": False, "error": str(error)}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
