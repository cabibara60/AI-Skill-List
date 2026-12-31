"""Kiểm tra công cụ trên dự án mẫu, không dùng cấu hình agent thật."""
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/skill-check.py"
CHECK = runpy.run_path(str(SCRIPT))
CATALOG = CHECK["load"](ROOT / "catalog.json")
SKILLS = CATALOG["skills"]


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value, encoding="utf-8", newline="\n")


class Checks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="skill check ")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.app = self.root / "ứng dụng"
        self.home = self.root / "home"
        self.home.mkdir()
        self.app.mkdir()
        self.skills = self.app / ".agents/skills"
        self.env = {**os.environ, "HOME": str(self.home), "USERPROFILE": str(self.home),
                    "CODEX_HOME": str(self.home / ".codex"), "PYTHONUTF8": "1",
                    "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
                    "IMPECCABLE_BIN": str(self.root / "missing-engine")}
        for key in ("GIT_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE"):
            self.env.pop(key, None)

    def run_check(self, *args, code=0):
        proc = subprocess.run([sys.executable, "-B", str(SCRIPT), "--project", str(self.app),
                               "--json", *map(str, args)], env=self.env, capture_output=True,
                              encoding="utf-8", cwd=self.root, timeout=20)
        self.assertEqual(code, proc.returncode, proc.stderr + proc.stdout[:1600])
        if code == 2:
            self.assertNotIn("Traceback", proc.stderr)
            return proc.stderr
        return json.loads(proc.stdout)

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.app), "-c", "user.name=Test",
                               "-c", "user.email=test@example.invalid", "-c", "commit.gpgsign=false",
                               *args], env=self.env, check=True, capture_output=True)

    def config(self, **data):
        write(self.app / ".agents/skill-check.json", json.dumps(data))

    def skill(self, name, root=None, front=""):
        path = (root or self.skills) / name / "SKILL.md"
        write(path, f"---\nname: {name}\ndescription: Nội dung thử\n{front}---\n")
        return path

    def test_catalog_profiles_and_documentation(self):
        docs = (ROOT / "DANH-MUC.md").read_text(encoding="utf-8")
        sample = (ROOT / "mau/AGENTS.md").read_text(encoding="utf-8")
        profiles = CHECK["load"](ROOT / "profiles/sets.json")
        for name, spec in SKILLS.items():
            source = CATALOG["sources"][spec["source"]]
            self.assertIn(source["repo"], docs if spec["source"] != "local" else sample)
            self.assertIn(spec.get("tree") or source.get("ref"), docs, name)
            for dep in [*spec.get("requires", []), *spec.get("execution", {}).values()]:
                self.assertIn(dep, SKILLS)
            if "tree" in spec:
                folder = ROOT / "skills" / name
                self.assertEqual(CHECK["metadata"](folder / "SKILL.md")[0], name)
                tree = CHECK["tree"](ROOT, spec["tree"])
                self.assertIsNotNone(tree)
                self.assertEqual(set(tree), {"SKILL.md", *spec.get("files", [])})
                for filename, (_, oid) in tree.items():
                    self.assertEqual(CHECK["blob"]((folder / filename).read_bytes()), oid, name)
                if f"skills/{name}" in sample:
                    self.assertIn(spec["tree"][:12], sample)
            else:
                hashes = spec["blob"] if isinstance(spec["blob"], list) else [spec["blob"]]
                for oid in hashes:
                    self.assertRegex(oid, r"^[0-9a-f]{40}$")
        for key, profile in profiles.items():
            self.assertIn(key, (ROOT / "KIEM-TRA.md").read_text(encoding="utf-8"))
            for level, names in profile.items():
                self.assertIn(level, CHECK["LEVELS"])
                self.assertFalse(set(names) - SKILLS.keys())
        shutil.copyfile(ROOT / "mau/skill-check.json", self.app / "example.json")
        self.config(**CHECK["load"](self.app / "example.json"))
        report = self.run_check(code=1)
        self.assertTrue(report["skills"]["orca-loop"]["manual"])
        self.assertIn("systematic-debugging", report["failed"])

    def test_local_markdown_links(self):
        files = [*ROOT.glob("*.md"), *(ROOT / "skills").rglob("*.md"), *(ROOT / "mau").glob("*.md")]
        for path in files:
            source = path.read_text(encoding="utf-8")
            self.assertEqual(source.count("\x60\x60\x60") % 2, 0, path)
            for href in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", source):
                if "://" in href or href.startswith("mailto:"):
                    continue
                file, _, fragment = href.partition("#")
                dest = path.parent / file if file else path
                self.assertTrue(dest.exists(), (path, href))
                if fragment:
                    titles = re.findall(r"^#{1,6} +(.+)$", dest.read_text(encoding="utf-8"), re.M)
                    anchors = [re.sub(r"[^\w -]", "", t.strip().lower()).replace(" ", "-")
                               for t in titles]
                    self.assertIn(fragment, anchors, (path, href))

    def test_discover_by_project_and_choose_execution_branch(self):
        write(self.app / "app/src/main/AndroidManifest.xml", "<manifest/>")
        self.skill("brainstorming")
        report = self.run_check(code=1)
        self.assertEqual(report["profiles"], ["core", "android", "planning"])
        self.assertIn("executing-plans", report["failed"])
        self.assertNotIn("subagent-driven-development", report["skills"])
        self.assertNotIn("android-profiler", report["failed"])
        self.assertNotIn("webapp-testing", report["skills"])
        delegated = self.run_check("--profile", "planning", "--execution", "delegated", code=1)
        self.assertIn("subagent-driven-development", delegated["failed"])
        self.assertNotIn("executing-plans", delegated["skills"])
        self.assertEqual(delegated["skills"]["writing-plans"]["reasons"], ["brainstorming"])

    def test_rea_requires_explicit_da_nas_selection(self):
        name = "reverse-engineer-anything"
        profiles = CHECK["load"](ROOT / "profiles/sets.json")
        self.assertEqual(profiles.pop("da-nas"), {"manual": [name]})
        common = [arg for key in profiles for arg in ("--profile", key)]
        self.assertNotIn(name, self.run_check(*common, code=1)["skills"])
        self.git("init", "-q")
        self.git("remote", "add", "origin", "https://github.com/DucAnh28/DA-NAS.git")
        self.git("remote", "set-url", "--push", "origin", "git@github.com:DucAnh28/DA-NAS.git")
        self.skill(name, self.home / ".agents/skills")
        rows = self.run_check("--profile", "da-nas")["skills"]
        self.assertEqual(list(rows), [name])
        self.assertEqual(rows[name]["status"], "MISSING")
        self.assertIsNone(rows[name]["path"])
        self.assertEqual(rows[name]["level"], "manual")
        path = self.skill(name)
        before = path.read_bytes()
        for rel in SKILLS[name]["files"]:
            write(path.parent / rel, "test")
        self.assertNotIn(name, self.run_check(code=1)["skills"])
        self.config(profiles=["da-nas"], pins={name: CHECK["blob"](before)})
        self.assertEqual(self.run_check()["skills"][name]["status"], "FILES")
        rows = self.run_check("--no-user", "--profile", "da-nas", "--skill", name)["skills"]
        self.assertEqual(list(rows), [name])
        self.assertEqual(rows[name]["scope"], "project")
        self.assertEqual(rows[name]["level"], "required")
        self.assertTrue(rows[name]["manual"])
        self.assertEqual(path.read_bytes(), before)

    def test_rea_rejects_unknown_fork_and_mixed_origins(self):
        name = "reverse-engineer-anything"
        self.git("init", "-q")
        self.assertIn("DucAnh28/DA-NAS", self.run_check("--profile", "da-nas", code=2))
        self.git("remote", "add", "origin", "https://github.com/other/DA-NAS.git")
        self.assertNotIn(name, self.run_check(code=1)["skills"])
        self.run_check("--skill", name, code=2)
        self.config(profiles=[], manual=[name])
        self.run_check(code=2)
        self.git("remote", "set-url", "origin", "ssh://git@github.com/DucAnh28/DA-NAS.git")
        self.git("remote", "set-url", "--push", "origin", "https://github.com/other/DA-NAS")
        error = self.run_check("--profile", "da-nas", code=2)
        self.assertIn("DucAnh28/DA-NAS", error)
        self.assertNotIn("github.com/other", error)

    def test_rea_ssh_alias_requires_explicit_confirmation(self):
        self.git("init", "-q")
        self.git("remote", "add", "origin", "git@work-host:DucAnh28/DA-NAS.git")
        opts = ["--profile", "da-nas", "--no-user"]
        self.run_check(*opts, code=2)
        self.run_check(*opts, "--github-ssh-alias", ".*", code=2)
        opts.extend(["--github-ssh-alias", "work-host"])
        self.assertEqual(list(self.run_check(*opts)["skills"]), ["reverse-engineer-anything"])
        self.git("remote", "set-url", "origin", "git@work-host:other/DA-NAS.git")
        self.run_check(*opts, code=2)

    def test_sibling_scripts_without_invoking_sibling(self):
        self.skill("executing-plans")
        rel = "../subagent-driven-development/scripts/task-brief"
        for item in SKILLS["executing-plans"]["files"]:
            if item != rel:
                write(self.skills / "executing-plans" / item, "test")
        report = self.run_check("--skill", "executing-plans", code=1)
        row = report["skills"]["executing-plans"]
        self.assertIn("Thiếu tệp " + rel, row["issues"])
        self.assertNotIn("subagent-driven-development", report["skills"])
        write(self.skills / "executing-plans" / rel, "test")
        row = self.run_check("--skill", "executing-plans", code=1)["skills"]["executing-plans"]
        self.assertFalse(any("Thiếu tệp" in msg for msg in row["issues"]))

    def test_files_vs_session_and_explicit_pin(self):
        path = self.skill("ponytail")
        pin = CHECK["blob"](path.read_bytes())
        self.config(required=["ponytail"], profiles=[], pins={"ponytail": pin})
        session = self.root / "session.json"
        for enabled, code in [(True, 0), (False, 1)]:
            entry = {"name": "ponytail", "path": str(path), "enabled": enabled}
            data = {"cwd": str(self.app), "skills": [entry]}
            write(session, json.dumps({"result": {"data": [data]}}))
            row = self.run_check("--session", session, code=code)["skills"]["ponytail"]
            self.assertEqual(row["session"], "enabled" if enabled else "disabled")
        write(session, json.dumps({"data": [{"cwd": str(self.root), "skills": []}]}))
        self.run_check("--session", session, code=2)
        self.assertEqual(self.run_check()["skills"]["ponytail"]["session"], "unknown")
        write(path, path.read_text(encoding="utf-8") + "Sửa riêng")
        self.assertEqual(self.run_check(code=1)["skills"]["ponytail"]["status"], "DIFF")

    def test_duplicate_and_broken_project_override(self):
        name = "security-audit"
        for base in (self.skills, self.home / ".agents/skills"):
            shutil.copytree(ROOT / "skills" / name, base / name)
        result = self.run_check("--skill", name, code=1)["skills"][name]
        self.assertEqual(result["status"], "CONFLICT")
        self.assertEqual(len(result["alternatives"]), 1)
        self.assertEqual(self.run_check("--no-user", "--skill", name)["skills"][name]["scope"], "project")
        path = self.skills / name / "SKILL.md"
        write(path, "---\nname: wrong-name\ndescription: example\n---\n")
        before = path.read_bytes()
        result = self.run_check("--skill", name, code=1)["skills"][name]
        self.assertEqual(result["status"], "BROKEN")
        self.assertEqual(before, path.read_bytes())

    def test_library_is_not_session_and_manual_is_not_activated(self):
        result = self.run_check("--profile", "orca")
        row = result["skills"]["orca-loop"]
        self.assertTrue(row["manual"])
        self.assertEqual(row["status"], "LIBRARY")
        self.assertFalse(result["failed"])
        self.assertFalse(list(self.app.iterdir()))
        self.run_check("--skill", "orca-loop", code=1)
        path = self.skill("humanizer", self.root / "library", "disable-model-invocation: true\n")
        row = self.run_check("--skill", "humanizer", "--library", path.parents[1], code=1)["skills"]["humanizer"]
        self.assertTrue(row["manual"])
        self.assertEqual(row["scope"], "library")

    def test_check_portable_in_git_with_both_object_formats(self):
        for fmt in ("sha1", "sha256"):
            with self.subTest(fmt=fmt):
                self.app = self.root / ("mẫu " + fmt)
                self.app.mkdir()
                self.git("init", "-q", "--object-format=" + fmt)
                skill = self.app / ".agents/skills/conventional-commits"
                shutil.copytree(ROOT / "skills/conventional-commits", skill)
                opts = ["--skill", "conventional-commits", "--portable"]
                self.git("add", ".")
                self.run_check(*opts, code=1)
                self.git("commit", "-qm", "test")
                report = self.run_check(*opts)
                self.assertEqual(report["skills"]["conventional-commits"]["head_gaps"], [])
                new = self.app / ".agents/skills/security-audit"
                shutil.copytree(ROOT / "skills/security-audit", new)
                self.git("add", ".")
                report = self.run_check("--skill", "security-audit", "--portable", code=1)
                self.assertEqual(report["skills"]["security-audit"]["head_gaps"],
                                 [".agents/skills/security-audit/SKILL.md"])
                self.assertEqual(self.git("status", "--porcelain").stdout.strip(),
                                 b"A  .agents/skills/security-audit/SKILL.md")

    def test_no_engine_and_graph_without_skill(self):
        main = self.skill("impeccable")
        write(main.parent / "scripts/VERSION", "0.1.56\n")
        graph = self.app / "graphify-out/graph.json"
        write(graph, '{"nodes":[]}')
        self.config(profiles=["ui"])
        report = self.run_check(code=1)
        ui = report["skills"]["impeccable"]
        self.assertIsNone(ui["tools"]["engine"])
        self.assertEqual(ui["status"], "PARTIAL")
        self.assertTrue(report["skills"]["graphify"]["tools"]["graph"])
        self.assertEqual(report["skills"]["graphify"]["status"], "MISSING")
        self.assertEqual(graph.read_text(), '{"nodes":[]}')

    def test_graphify_version_probes_only_explicit_cli(self):
        path = self.skill("graphify")
        write(path.parent / ".graphify_version", "0.9.133")
        write(path.parent / "references/query.md", "Hướng dẫn")
        args = type("Args", (), {"graphify_cli": None})
        issues = []
        with patch("subprocess.run") as run:
            CHECK["tools_for"]("graphify", SKILLS["graphify"], path.parent, self.app, args, issues)
            run.assert_not_called()
            args.graphify_cli = Path(sys.executable)
            run.return_value.returncode = 0
            run.return_value.stdout = b"graphify 0.9.100\n"
            CHECK["tools_for"]("graphify", SKILLS["graphify"], path.parent, self.app, args, issues)
            self.assertEqual(run.call_args.args[0], [sys.executable, "--version"])
            self.assertIn("CLI và skill Graphify lệch phiên bản", issues)
            run.return_value.returncode = 1
            CHECK["tools_for"]("graphify", SKILLS["graphify"], path.parent, self.app, args, issues)
            self.assertIn("Graphify không trả phiên bản", issues)

    def test_app_scope_and_parent_rules(self):
        self.git("init", "-q")
        child = self.app / "sub"
        child.mkdir()
        self.config(profiles=["verification"])
        write(child / ".agents/skill-check.json",
              '{"profiles":[],"required":["conventional-commits"],"project_only":["conventional-commits"]}')
        shutil.copytree(ROOT / "skills/conventional-commits", self.skills / "conventional-commits")
        self.app = child
        rows = self.run_check()["skills"]
        self.assertEqual(list(rows), ["conventional-commits"])
        self.assertEqual(rows["conventional-commits"]["scope"], "project")

    def test_existing_project_link_is_not_portable(self):
        self.git("init", "-q")
        name = "security-audit"
        target = self.root / "source" / name
        shutil.copytree(ROOT / "skills" / name, target)
        self.skills.mkdir(parents=True)
        link = self.skills / name
        if os.name == "nt":
            env = {**self.env, "LINK_PATH": str(link), "SRC_PATH": str(target)}
            subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                            "New-Item -ItemType Junction -Path $env:LINK_PATH -Target $env:SRC_PATH | Out-Null"],
                           check=True, env=env, cwd=self.root)
        else:
            link.symlink_to(target, target_is_directory=True)
        try:
            before = (target / "SKILL.md").read_bytes()
            row = self.run_check("--skill", name, "--portable", code=1)["skills"][name]
            self.assertTrue(row["linked"])
            self.assertEqual(before, (target / "SKILL.md").read_bytes())
        finally:
            if os.name == "nt":
                link.rmdir()
            else:
                link.unlink()

    def test_web_and_backend_in_same_application(self):
        write(self.app / "src/App.tsx", "test")
        write(self.app / "go.mod", "module demo")
        result = self.run_check(code=1)
        self.assertEqual(result["profiles"], ["core", "web", "backend"])
        self.assertIn("webapp-testing", result["failed"])
        self.assertIn("systematic-debugging", result["failed"])
        self.assertNotIn("sql-query-tuning", result["failed"])
        self.assertNotIn("orca-loop", result["skills"])

    def test_private_pin_and_manual_policy(self):
        doc = self.skill("humanizer", self.home / ".agents/skills")
        write(doc.parent / "agents/openai.yaml", "policy:\n  allow_implicit_invocation: false\n")
        self.config(profiles=[], required=["humanizer"], project_only=["humanizer"],
                    pins={"humanizer": CHECK["blob"](doc.read_bytes())})
        row = self.run_check(code=1)["skills"]["humanizer"]
        self.assertTrue(row["manual"])
        self.assertEqual(row["scope"], "user")
        self.assertEqual(row["status"], "PARTIAL")

    def test_impeccable_engine_mismatch_and_no_wrapper_launch(self):
        doc = self.skill("impeccable")
        write(doc.parent / "scripts/VERSION", "0.1.55")
        issues = []
        args = type("Args", (), {"impeccable_bin": Path(sys.executable)})
        with patch("subprocess.run") as run:
            run.return_value.returncode = 0
            run.return_value.stdout = b"impeccable-engine 0.1.50\n"
            info = CHECK["tools_for"]("impeccable", SKILLS["impeccable"], doc.parent, self.app, args, issues)
            self.assertEqual(info["engine_version"], "0.1.50")
            self.assertEqual(info["expected_engine"], "0.1.55")
            self.assertEqual(len(issues), 2)
            run.assert_called_once()
            wrapper = self.root / "launcher.cmd"
            write(wrapper, "exit 1")
            with self.assertRaises(ValueError):
                CHECK["probe"](wrapper, "engine-probe", "")
            run.assert_called_once()

    def test_bad_settings(self):
        self.run_check("--profile", "unknown", code=2)
        self.run_check("--skill", "unknown", code=2)
        self.config(pins={"ponytail": "xyz"})
        self.run_check(code=2)
        self.config(required="ponytail")
        self.run_check(code=2)
        self.config(execution="other")
        self.run_check(code=2)


if __name__ == "__main__":
    unittest.main()
