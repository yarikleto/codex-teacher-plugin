"""Exercise the real CLI and app server without signing in or starting a model."""
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/teacher"
MARKETPLACE = ROOT / ".agents/plugins/marketplace.json"
IDENTIFIER = "teacher@codex-teacher"


@unittest.skipUnless(shutil.which("codex"), "Install Codex CLI for the integration check")
class CodexIntegration(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="teacher plugin integration ")
        self.addCleanup(temp.cleanup)
        home = Path(temp.name).resolve()
        self.course = home / "study"
        self.course.mkdir()
        self.codex = home / ".codex"
        self.codex.mkdir()
        self.env = {
            "PATH": os.environ["PATH"],
            "HOME": str(home),
            "CODEX_HOME": str(self.codex),
            "LANG": "en_US.UTF-8",
            "TEACHER_TODAY": "2026-05-03",
        }

    def command(self, *args, payload=None):
        process = subprocess.run(args, input=json.dumps(payload or {}), text=True,
                                 capture_output=True, cwd=self.course, env=self.env, timeout=30)
        self.assertEqual(process.returncode, 0, process.stderr + process.stdout)
        return json.loads(process.stdout)

    def plugin(self, *args):
        return self.command("codex", "plugin", *args, "--json")

    def inspect_installation(self):
        """Ask the app server what a new session would discover."""
        with subprocess.Popen(["codex", "app-server", "--stdio"], env=self.env, cwd=self.course,
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as server:
            timeout = threading.Timer(30, server.kill)
            timeout.start()

            def rpc(number, method, **params):
                message = {"method": method, "params": params}
                if number:
                    message["id"] = number
                server.stdin.write(json.dumps(message) + "\n")
                server.stdin.flush()
                if not number:
                    return
                for line in server.stdout:
                    response = json.loads(line)
                    if response.get("id") == number:
                        self.assertNotIn("error", response)
                        return response["result"]
                self.fail(f"Codex stopped while processing {method}.")

            try:
                init = rpc(1, "initialize", clientInfo={"name": "teacher_test", "version": "1.0.0"},
                           capabilities={"experimentalApi": True})
                self.assertEqual(Path(init["codexHome"]).resolve(), self.codex)
                rpc(None, "initialized")
                plugin = rpc(2, "plugin/read", marketplacePath=str(MARKETPLACE), pluginName="teacher")["plugin"]
                skills = rpc(3, "skills/list", cwds=[str(self.course)], forceReload=True)["data"][0]
                hooks = rpc(4, "hooks/list", cwds=[str(self.course)])["data"][0]
                return plugin, skills, hooks
            finally:
                server.stdin.close()
                try:
                    server.wait(timeout=5)
                finally:
                    if server.poll() is None:
                        server.kill()
                    timeout.cancel()

    def test_install_discover_use_and_remove(self):
        source = self.plugin("marketplace", "add", str(ROOT))
        self.assertEqual(source["marketplaceName"], "codex-teacher")
        install = self.plugin("add", IDENTIFIER)
        cache = Path(install["installedPath"]).resolve()
        self.assertIn(self.codex, cache.parents)
        self.assertEqual(install["pluginId"], IDENTIFIER)
        self.assertEqual(install["version"], json.loads((PLUGIN / "plugin.json").read_text())["version"])
        installed = self.plugin("list", "--marketplace", "codex-teacher")["installed"]
        self.assertTrue(any(row["pluginId"] == IDENTIFIER and row["enabled"] for row in installed))

        plugin, skills, hooks = self.inspect_installation()
        self.assertEqual(plugin["onboardingSkill"]["name"], "teacher:start-learning")
        self.assertEqual(plugin["summary"]["interface"]["displayName"], "Teacher")
        self.assertFalse(skills.get("errors"))
        loaded = [s for s in skills["skills"] if s.get("pluginId") == IDENTIFIER]
        expected = {"teacher:" + p.parent.name for p in (PLUGIN / "skills").glob("*/SKILL.md")}
        self.assertEqual({s["name"] for s in loaded}, expected)
        for skill in loaded:
            self.assertTrue(skill["enabled"])
            self.assertIn(cache, Path(skill["path"]).parents)
            self.assertIn("$" + skill["name"], skill["interface"]["defaultPrompt"])
        self.assertFalse(hooks["errors"] or hooks["warnings"])
        own = [h for h in hooks["hooks"] if h.get("pluginId") == IDENTIFIER]
        self.assertEqual(len(own), 1)
        self.assertEqual(own[0]["eventName"], "sessionStart")
        self.assertEqual(own[0]["trustStatus"], "untrusted")

        helper = cache / "scripts/teacher.py"
        args = [sys.executable, "-I", "-B", str(helper)]
        self.command(*args, "setup", payload={"course": {"slug": "python", "title": "Python"}})
        self.command(*args, "taught", payload={"name": "Loops"})
        self.env["TEACHER_TODAY"] = "2026-05-04"
        # Check the expanded command before running it on synthetic hook input.
        hook = shlex.split(own[0]["command"])
        self.assertEqual(hook, ["python3", "-I", "-B", str(helper), "session-start"])
        result = self.command(*hook, payload={"cwd": str(self.course), "source": "startup",
                                             "hook_event_name": "SessionStart"})
        self.assertIn("Topics due: 1.", result["hookSpecificOutput"]["additionalContext"])
        self.plugin("remove", IDENTIFIER)
        self.plugin("marketplace", "remove", "codex-teacher")
        self.assertFalse(cache.exists())
        self.assertTrue((self.course / ".codex-teacher/progress/topics/loops.json").is_file())


if __name__ == "__main__":
    unittest.main()
