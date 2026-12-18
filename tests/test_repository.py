"""Package contracts checked with only the standard library."""
import ast
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/teacher"
SKILLS = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
MANIFEST = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
OPENAI = MANIFEST["extensions"]["com.openai"]


class PackageTests(unittest.TestCase):
    def test_marketplace_points_at_a_single_codex_plugin(self):
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        self.assertEqual(catalog["name"], "codex-teacher")
        [entry] = catalog["plugins"]
        self.assertEqual(entry["source"]["source"], "local")
        self.assertEqual((ROOT / entry["source"]["path"]).resolve(), PLUGIN)
        self.assertEqual(entry["name"], MANIFEST["name"])
        self.assertRegex(MANIFEST["version"], r"^\d+\.\d+\.\d+$")
        self.assertEqual((PLUGIN / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())
        self.assertEqual(MANIFEST["license"], "MIT")
        self.assertEqual((PLUGIN / OPENAI["onboardingSkill"]).resolve(), PLUGIN / "skills/start-learning/SKILL.md")
        for field in ("composerIcon", "logo"):
            path = (PLUGIN / OPENAI["interface"][field]).resolve()
            self.assertIn(PLUGIN, path.parents)
            self.assertTrue(path.read_bytes().startswith(b"\x89PNG"))
        self.assertEqual(set(OPENAI), {"hooks", "interface", "onboardingSkill"})

    def test_only_one_startup_hook(self):
        hooks = json.loads((PLUGIN / OPENAI["hooks"]).read_text())["hooks"]
        self.assertEqual(list(hooks), ["SessionStart"])
        [group] = hooks["SessionStart"]
        [handler] = group["hooks"]
        self.assertEqual(handler["type"], "command")
        self.assertEqual(handler["command"], 'python3 -I -B "${PLUGIN_ROOT}/scripts/teacher.py" session-start')

    def test_each_skill_is_selectable_and_has_an_english_prompt(self):
        self.assertEqual(len(SKILLS), 17)
        guide = (PLUGIN / "references/tutor.md").read_text()
        routes = re.findall(r"\]\(\.\./skills/([a-z-]+)/SKILL\.md\)", guide)
        self.assertCountEqual(routes, [skill.parent.name for skill in SKILLS])
        for skill in SKILLS:
            with self.subTest(skill=skill.parent.name):
                heading, metadata, body = skill.read_text().split("---\n", 2)
                self.assertEqual(heading, "")
                values = dict(row.split(": ", 1) for row in metadata.strip().splitlines())
                self.assertEqual(set(values), {"name", "description"})
                self.assertEqual(values["name"], skill.parent.name)
                self.assertRegex(values["name"], r"^[a-z]+(?:-[a-z]+)*$")
                self.assertLessEqual(len(json.loads(values["description"])), 350)
                self.assertIn("Teach in English.", body)
                self.assertIn("../../references/tutor.md", body)
                self.assertIn("../../references/progress.md", body)
                ui = (skill.parent / "agents/openai.yaml").read_text()
                self.assertIn("Use $teacher:" + values["name"] + " ", ui)
                self.assertIn("short_description:", ui)
                self.assertIn("display_name:", ui)

    def test_all_internal_skill_links_resolve_inside_the_package(self):
        for path in PLUGIN.rglob("*.md"):
            for ref in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                if ref.startswith(("https://", "http://", "#")):
                    continue
                with self.subTest(path=path, link=ref):
                    target = (path.parent / ref.split("#")[0]).resolve()
                    self.assertIn(PLUGIN, target.parents)
                    self.assertTrue(target.is_file(), target)

    def test_public_guide_lists_all_skills(self):
        guide = (ROOT / "docs/study-guide.md").read_text(encoding="utf-8")
        names = re.findall(r"\]\(\.\./plugins/teacher/skills/([a-z-]+)/SKILL\.md\)", guide)
        self.assertCountEqual(names, [skill.parent.name for skill in SKILLS])

    def test_documentation_links_and_previews_resolve(self):
        for path in [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]:
            content = path.read_text(encoding="utf-8")
            refs = re.findall(r"\]\(([^)]+)\)", content)
            refs += re.findall(r'(?:href|src|srcset)="([^"]+)"', content)
            for ref in refs:
                if ref.startswith(("https://", "http://")):
                    continue
                with self.subTest(file=path.name, ref=ref):
                    name, _, anchor = ref.partition("#")
                    target = (path.parent / name).resolve() if name else path
                    self.assertIn(ROOT, target.parents)
                    self.assertTrue(target.exists(), target)
                    if anchor:
                        headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                        self.assertIn(anchor, [h.lower().replace(" ", "-") for h in headings])

    def test_no_cyrillic_in_english_sources(self):
        paths = [ROOT / "README.md", ROOT / "LICENSE"]
        for source in (ROOT / ".agents", ROOT / ".github", PLUGIN, ROOT / "docs", ROOT / "tests", ROOT / "tools"):
            paths.extend(p for p in source.rglob("*") if p.suffix in
                         (".md", ".txt", ".py", ".cjs", ".html", ".yaml", ".yml", ".json", ".svg"))
        for path in paths:
            with self.subTest(file=path):
                self.assertNotRegex(path.read_text(encoding="utf-8"),
                                    r"[\u0400-\u052f\u1c80-\u1c8f\u2de0-\u2dff\ua640-\ua69f]")

    def test_no_foreign_runtime_tokens_or_generated_files_ship(self):
        for path in PLUGIN.rglob("*"):
            self.assertFalse(path.is_symlink(), path)
            if path.is_dir() or path == PLUGIN / "assets/icon.png":
                continue
            self.assertTrue(path.suffix in {".py", ".md", ".json", ".yaml", ".html"} or path.name == "LICENSE", path)
            text = path.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"(?i)claude|AskUserQuestion|\$ARGUMENTS|user-invocable:|allowed-tools:|context: fork")
            self.assertNotIn("\x00", text)

    def test_helpers_have_no_network_or_process_launching_code(self):
        allowed = {"csv", "datetime", "hashlib", "io", "json", "os", "pathlib", "progress", "re",
                   "shutil", "stat", "sys", "time"}
        scripts = sorted(PLUGIN.rglob("*.py"))
        self.assertEqual([s.name for s in scripts], ["progress.py", "teacher.py"])
        for script in scripts:
            for node in ast.walk(ast.parse(script.read_text())):
                if isinstance(node, ast.Import):
                    self.assertTrue(all(item.name in allowed for item in node.names))
                if isinstance(node, ast.ImportFrom):
                    self.assertIn(node.module, allowed)
                if isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Name):
                        self.assertNotIn(node.func.id, ("exec", "eval", "compile", "__import__"))
                    if isinstance(node.func, ast.Attribute):
                        self.assertNotRegex(node.func.attr, r"^(system|popen|fork|spawn.*|exec[lv].*)$")


if __name__ == "__main__":
    unittest.main()
