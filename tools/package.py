"""Build the local marketplace ZIP from an explicit set of distributable files."""
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/teacher"


def files():
    for name in (
        ".agents/plugins/marketplace.json", ".gitignore", "LICENSE", "README.md",
        "docs/development.md", "docs/study-guide.md", "docs/lesson-preview.png",
        "docs/cover.webp", "docs/cover-compact.webp", "docs/binary-search.webp",
        "tools/package.py",
        "plugins/teacher/plugin.json", "plugins/teacher/LICENSE",
        "plugins/teacher/assets/icon.png", "plugins/teacher/hooks/hooks.json",
    ):
        yield ROOT / name
    for pattern in (
        "scripts/*.py", "references/*.md", "skills/*/SKILL.md", "skills/*/agents/openai.yaml",
        "skills/*/references/*.md", "skills/*/template.html",
    ):
        yield from PLUGIN.glob(pattern)
    for pattern in ("test_*.py", "engine.py", "*.test.cjs"):
        yield from (ROOT / "tests").glob(pattern)


def package(destination):
    version = json.loads((PLUGIN / "plugin.json").read_text())["version"]
    basename = f"codex-teacher-{version}"
    destination.mkdir(exist_ok=True, parents=True)
    target = destination / f"{basename}.zip"
    with ZipFile(target, "w") as archive:
        for source in sorted(files()):
            if not source.is_file() or source.resolve() != source:
                raise ValueError(f"Expected a regular source file: {source}")
            name = f"{basename}/{source.relative_to(ROOT).as_posix()}"
            entry = ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            entry.compress_type = ZIP_DEFLATED
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, source.read_bytes())
    return target


if __name__ == "__main__":
    print(package(ROOT / "dist"))
