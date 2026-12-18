"""Run storage regression cases against isolated, explicitly supplied fixture folders."""
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plugins/teacher/scripts"))
import teacher


def run_fixture(cwd, operation, request, dry_run):
    return teacher.progress.execute(os.environ["CODEX_TEACHER_DB"], operation, request, dry_run)


if __name__ == "__main__":
    sys.exit(teacher.main(sys.argv[1:], run_fixture))
