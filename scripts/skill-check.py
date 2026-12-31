#!/usr/bin/env python3
"""Kiểm tra skill trong một ứng dụng hoặc worktree. Không cài hay gọi skill."""

import argparse
import hashlib
import json
import os
import platform
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ("manual", "optional", "required")


def load(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict):
        raise ValueError(f"{path} phải chứa một đối tượng JSON")
    return data


def git(directory, *args):
    """Đọc đối tượng Git cục bộ, không làm mới index, chạy hook hay fetch."""
    try:
        result = subprocess.run(
            ["git", "--no-optional-locks", "-C", str(directory), *args],
            env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"},
            capture_output=True, timeout=10, check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    return result.stdout.decode("utf-8", "replace") if result.returncode == 0 else None


def tree(directory, ref, *paths):
    output = git(directory, "ls-tree", "-rz", ref, "--", *paths)
    if output is None:
        return None
    entries = {}
    for entry in output.split("\0"):
        if entry:
            meta, path = entry.split("\t", 1)
            mode, _, oid = meta.split()
            entries[path] = (mode, oid)
    return entries


def blob(data, normalize=True, *, width=40):
    if normalize:
        data = data.replace(b"\r\n", b"\n")
    header = f"blob {len(data)}\0".encode()
    digest = hashlib.sha256 if width == 64 else hashlib.sha1
    return digest(header + data).hexdigest()


def config_for(base, app, skills):
    chain = [app]
    while chain[-1] != base:
        chain.append(chain[-1].parent)
    options = {}
    for directory in chain:
        path = directory / ".agents/skill-check.json"
        if path.is_file():
            options = load(path)
            break
    extra = set(options) - {"profiles", "execution", "pins", "project_only", *LEVELS}
    if extra:
        raise ValueError(f"Khóa cấu hình không hỗ trợ: {sorted(extra)}")
    for key in ("profiles", "project_only", *LEVELS):
        items = options.get(key, [])
        if not isinstance(items, list) or not all(isinstance(x, str) for x in items):
            raise ValueError(f"{key} cần một danh sách tên")
    pins = options.get("pins", {})
    if not isinstance(pins, dict) or any(
        k not in skills or not isinstance(v, str) or not re.fullmatch("[0-9a-f]{40}", v)
        for k, v in pins.items()
    ):
        raise ValueError("pins yêu cầu tên trong danh mục và mã blob Git 40 ký tự của SKILL.md")
    if options.get("execution", "self") not in ("self", "delegated"):
        raise ValueError("execution phải là self hoặc delegated")
    for key in ("project_only", *LEVELS):
        for name in options.get(key, []):
            if name not in skills:
                raise ValueError(f"Chưa có trong catalog.json: {name}")
    return chain, options


def project_profiles(app, installed):
    profiles = ["core"]
    if any((app / marker).is_file() for marker in (
        "AndroidManifest.xml", "src/main/AndroidManifest.xml",
        "app/src/main/AndroidManifest.xml", "android/app/src/main/AndroidManifest.xml"
    )):
        profiles.append("android")
    if any((app / p).is_file() for p in (
        "index.html", "public/index.html", "src/App.vue", "src/App.tsx",
        "vite.config.ts", "vite.config.js", "next.config.js", "next.config.ts", "next.config.mjs"
    )):
        profiles.append("web")
    if any((app / p).is_file() for p in ("go.mod", "pom.xml", "manage.py", "server.js", "server.ts")):
        profiles.append("backend")
    if installed.intersection({"writing-plans", "brainstorming", "executing-plans"}):
        profiles.append("planning")
    return profiles


def require_project(base, repo, ssh_alias):
    """Đối chiếu origin cục bộ ở cả hai chiều, không kết nối hoặc in URL."""
    host = r"github\.com"
    if ssh_alias is not None:
        if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", ssh_alias):
            raise ValueError("Bí danh SSH không hợp lệ")
        host = f"(?:{host}|{re.escape(ssh_alias)})"
    pattern = re.compile(rf"(?:https://github\.com/|git@{host}:|ssh://git@{host}/)"
                         + re.escape(repo) + r"(?:\.git)?/?", re.ASCII | re.I)
    for flags in ((), ("--push",)):
        urls = git(base, "remote", "get-url", *flags, "--all", "origin")
        if not urls or not all(pattern.fullmatch(url) for url in urls.splitlines()):
            raise ValueError(f"Chỉ dành cho {repo}. Kiểm tra origin (fetch và push) "
                             "và --github-ssh-alias nếu dùng bí danh đã xác minh.")

def select(args, app, options, profiles, skills, installed):
    focused = bool(args.profile or args.skill)
    selected = args.profile or ([] if focused else options.get("profiles"))
    if selected is None:
        selected = project_profiles(app, installed)
    mode = args.execution or options.get("execution", "self")
    manual = set(options.get("manual", []))
    wanted = {}

    def add(name, level, reason, stack=()):
        if name not in skills:
            raise ValueError(f"Chưa có trong catalog.json: {name}")
        if name in stack:
            raise ValueError(f"Vòng phụ thuộc tại {name}")
        row = wanted.setdefault(name, {"level": level, "reasons": []})
        if reason not in row["reasons"]:
            row["reasons"].append(reason)
        if LEVELS.index(level) < LEVELS.index(row["level"]):
            return
        row["level"] = level
        spec = skills[name]
        deps = list(spec.get("requires", []))
        if "execution" in spec:
            deps.append(spec["execution"][mode])
        for dep in deps:
            add(dep, level, name, (*stack, name))

    for profile in selected:
        if profile not in profiles:
            raise ValueError(f"Bộ không hợp lệ: {profile}")
        for level in LEVELS:
            for name in profiles[profile].get(level, []):
                add(name, level, profile)
    if not focused:
        for level in LEVELS:
            for name in options.get(level, []):
                add(name, level, "project")
        if (app / "graphify-out/graph.json").is_file() or "graphify" in installed:
            add("graphify", "optional", "project")
    for name in args.skill:
        add(name, "required", "--skill")
    if not wanted:
        raise ValueError("Chọn ít nhất một bộ hoặc skill")
    for name, row in wanted.items():
        row["manual"] = bool(skills[name].get("manual") or name in manual)
    return selected, mode, wanted


def metadata(path):
    """Chỉ đọc các trường đơn giản trong front matter, không diễn giải YAML."""
    text = path.read_text(encoding="utf-8-sig")
    match = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", text, re.S)
    if not match:
        raise ValueError("Thiếu front matter")
    front = match[1]
    names = re.findall(r"^name:[ \t]*([^\n#]+)", front, re.M)
    if len(names) != 1 or not re.search(r"^description:[ \t]*\S", front, re.M):
        raise ValueError("Cần một name và description")
    name = names[0].strip().strip("\"'")
    if not re.fullmatch("[A-Za-z0-9_.-]+", name):
        raise ValueError("Tên không hợp lệ")
    manual = bool(re.search(r"^disable-model-invocation:\s*true\b", front, re.M | re.I))
    policy = path.parent / "agents/openai.yaml"
    if policy.is_file():
        manual |= bool(re.search(r"(?m)^\s*allow_implicit_invocation:\s*false\b",
                                 policy.read_text(encoding="utf-8-sig")))
    return name, manual


def discover(roots):
    result = {}
    for scope, root in roots:
        if not root.is_dir():
            continue
        for directory in sorted(root.iterdir()):
            path = directory / "SKILL.md"
            error = None
            name, manual = directory.name, False
            try:
                attrs = directory.lstat()
                linked = stat.S_ISLNK(attrs.st_mode) or (
                    getattr(attrs, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
                )
                if not linked and not stat.S_ISDIR(attrs.st_mode):
                    continue
                if not path.is_file():
                    raise ValueError("Thiếu SKILL.md hoặc liên kết hỏng")
                name, manual = metadata(path)
                if name != directory.name:
                    result.setdefault(directory.name, []).append(
                        (scope, path, False, f"SKILL.md khai báo tên {name}"))
            except (OSError, ValueError, RuntimeError) as exc:
                error = str(exc)
            result.setdefault(name, []).append((scope, path, manual, error))
    return result


def session_snapshot(path, app):
    if not path:
        return None
    payload = load(path)
    entries = payload.get("result", payload).get("data", [])
    blocks = [b for b in entries if b.get("cwd") and Path(b["cwd"]).resolve() == app]
    if len(blocks) != 1 or not isinstance(blocks[0].get("skills"), list):
        raise ValueError("Cần đúng một kết quả skills/list cho thư mục đang kiểm tra")
    return blocks[0]


def session_state(snapshot, name, path):
    if snapshot is None:
        return "unknown"
    matches = [s for s in snapshot["skills"] if s.get("name") == name]
    for item in matches:
        if path and item.get("path") and Path(item["path"]).resolve() == path.resolve():
            return "enabled" if item.get("enabled") is True else "disabled"
    return "other" if matches else "absent"


def probe(executable, argument, pattern):
    """Chỉ gọi tệp do người dùng chỉ định ngay trên dòng lệnh."""
    if not executable.is_absolute() or not executable.is_file():
        raise ValueError("Dùng đường dẫn tuyệt đối tới tệp thực thi tin cậy")
    if executable.suffix.lower() in (".bat", ".cmd") or (os.name == "nt" and executable.suffix.lower() != ".exe"):
        raise ValueError("Chỉ dùng tệp thực thi trực tiếp, bỏ qua trình khởi chạy")
    if argument == "engine-probe":
        with executable.open("rb") as stream:
            if stream.read(2) == b"#!":
                raise ValueError("Cần engine Impeccable thực, không dùng script có thể tải về")
    try:
        result = subprocess.run([str(executable), argument], capture_output=True, timeout=6,
                                env={**os.environ, "IMPECCABLE_LAUNCHER_PROBE": "1",
                                     "PYTHONDONTWRITEBYTECODE": "1"})
    except (OSError, subprocess.TimeoutExpired):
        return None
    version = re.search(pattern, result.stdout.decode("utf-8", "replace"))
    return version[1] if result.returncode == 0 and version else None


def engine_candidate(directory, version):
    custom = os.environ.get("IMPECCABLE_BIN")
    if custom:
        return Path(custom) if Path(custom).is_file() and os.access(custom, os.X_OK) else None
    binary = "impeccable.exe" if os.name == "nt" else "impeccable"
    system = platform.system().lower()
    machine = platform.machine().lower()
    arch = {"amd64": "x64", "x86_64": "x64", "aarch64": "arm64"}.get(machine, machine)
    home = Path.home() / ".impeccable"
    cache = Path(os.environ.get("IMPECCABLE_HOME") or home)
    paths = [
        directory / "scripts/bin" / f"{system}-{arch}" / binary,
        home / "bin" / binary, cache / "bin" / version / binary,
        cache / "codex-hooks/bin" / binary,
    ]
    found = shutil.which(binary)
    if found:
        paths.append(Path(found))
    return next((p for p in paths if p.is_file() and os.access(p, os.X_OK)), None)


def tools_for(name, spec, directory, app, args, issues):
    tools = {}
    for command in spec.get("cli", []):
        exe = shutil.which(command)
        if command == "graphify" and args.graphify_cli:
            exe = args.graphify_cli
        tools[command] = str(exe) if exe else None
        if not exe:
            issues.append(f"Thiếu CLI {command}")
    if name == "graphify":
        graph = app / "graphify-out/graph.json"
        tools["graph"] = graph.is_file() and graph.stat().st_size > 0
        if args.graphify_cli:
            version = probe(args.graphify_cli, "--version", r"(?im)^graphify\s+(\S+)")
            tools["cli_version"] = version
            if not version:
                issues.append("Graphify không trả phiên bản")
        if directory:
            stamp = directory / ".graphify_version"
            if stamp.is_file():
                actual = stamp.read_text(encoding="utf-8-sig").strip()
                tools["skill_version"] = actual
                if actual != spec["version"]:
                    issues.append(f"Mốc Graphify {spec['version']}, tìm thấy {actual}")
                if tools.get("cli_version") and actual != tools["cli_version"]:
                    issues.append("CLI và skill Graphify lệch phiên bản")
    if name == "impeccable" and directory:
        stamp = directory / "scripts/VERSION"
        version = stamp.read_text(encoding="utf-8-sig").strip() if stamp.is_file() else ""
        tools["expected_engine"] = version
        if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
            issues.append("Không xác định được phiên bản engine")
        else:
            if version != spec["engine"]:
                issues.append(f"Mốc engine {spec['engine']}, scripts/VERSION yêu cầu {version}")
            engine = args.impeccable_bin or engine_candidate(directory, version)
            tools["engine"] = str(engine) if engine else None
            if not engine:
                issues.append("Chưa thấy engine Impeccable, vẫn có thể đọc hướng dẫn")
            elif args.impeccable_bin:
                tools["engine_version"] = probe(engine, "engine-probe", r"^impeccable-engine\s+(\S+)")
                if tools["engine_version"] != version:
                    issues.append("Engine không trả đúng bản trong scripts/VERSION")
    return tools


def in_head(paths, base, head):
    if head is None:
        return None
    gaps = []
    for path in paths:
        rel = path.relative_to(base).as_posix()
        stored = head.get(rel)
        if not stored or stored[0] not in ("100644", "100755") or path.resolve() != path:
            gaps.append(rel)
        else:
            raw = path.read_bytes()
            width = len(stored[1])
            if stored[1] not in (blob(raw, width=width), blob(raw, normalize=False, width=width)):
                gaps.append(rel)
    return gaps


def inspect(name, row, spec, candidates, ctx):
    app, base, head, options, session, args = ctx
    if spec.get("project_repo"):
        candidates = [v for v in candidates if v[0] == "project"]
    visible = [v for v in candidates if v[0] != "library"]
    chosen = candidates[0] if candidates else None
    scope, path, manual, error = chosen or (None, None, False, None)
    directory = path.parent if path and not error else None
    pin = options.get("pins", {}).get(name)
    row.update(scope=scope, path=str(path) if path else None, manual=row["manual"] or manual,
               pin=pin, session=session_state(session, name, path),
               alternatives=[str(v[1]) for v in visible[1:]], issues=[])
    issues = row["issues"]
    if directory is None:
        status = "BROKEN" if error else "MISSING"
        issues.append(error or "Chưa tìm thấy trong phạm vi đã quét")
    else:
        actual = blob(path.read_bytes())
        row["blob"] = actual
        expected = spec.get("blob")
        if spec.get("tree") and not pin:
            internal = tree(ROOT, spec["tree"])
            if internal is None:
                issues.append("Chưa đọc được cây Git chuẩn của skill nội bộ")
            else:
                expected = internal["SKILL.md"][1]
                for rel, (mode, oid) in internal.items():
                    file = directory / rel
                    if rel != "SKILL.md" and file.is_file() and blob(file.read_bytes()) != oid:
                        issues.append(f"Khác bản chuẩn ở {rel}")
                    if mode == "100755" and os.name != "nt" and not os.access(file, os.X_OK):
                        issues.append(f"Thiếu quyền thực thi {rel}")
        expected = pin or expected
        if expected and actual not in (expected if isinstance(expected, list) else [expected]):
            issues.append("SKILL.md khác " + ("bản ghim dự án" if pin else "mốc danh mục"))
        status = "DIFF" if issues else "FILES"
        files = list(spec.get("files", []))
        if name == "impeccable":
            files.append("scripts/impeccable.cmd" if os.name == "nt" else "scripts/impeccable")
        required = [path]
        for rel in files:
            file = directory / rel
            if not file.is_file() or not file.stat().st_size:
                issues.append(f"Thiếu tệp {rel}")
                status = "PARTIAL"
            else:
                required.append(file)
        if scope == "project":
            row["linked"] = path.resolve() != path
            row["head_gaps"] = in_head([Path(os.path.abspath(p)) for p in required], base, head)
        if scope == "library":
            status = "LIBRARY"
            issues.append("Chỉ có trong thư viện")
        if len(visible) > 1 and any(v[1].resolve() != path.resolve() for v in visible[1:]):
            issues.append("Trùng tên, đối chiếu đúng đường dẫn của dự án")
            if status == "FILES" and not pin and name not in options.get("project_only", []):
                status = "CONFLICT"
    old_count = len(issues)
    row["tools"] = tools_for(name, spec, directory, app, args, issues)
    if name in options.get("project_only", []) and scope != "project":
        issues.append("Dự án yêu cầu bản cục bộ")
    if spec.get("project_repo") and row.get("linked"):
        issues.append("Cần thư mục thật trong dự án")
    if row["session"] not in ("enabled", "unknown"):
        issues.append("Phiên chưa nhận đúng bản đã chọn")
    if args.portable and scope and (scope != "project" or row.get("head_gaps") != []):
        issues.append("Chưa xác nhận đủ tệp cùng nội dung trong HEAD của dự án")
    if status == "FILES" and len(issues) > old_count:
        status = "PARTIAL"
    row["status"] = status


def check(args):
    app = args.project.resolve(strict=True)
    if not app.is_dir():
        raise ValueError("Cần thư mục dự án")
    base = next((p for p in [app, *app.parents] if (p / ".git").exists()), app)
    catalog = load(ROOT / "catalog.json")
    skills = catalog["skills"]
    profiles = load(ROOT / "profiles/sets.json")
    chain, options = config_for(base, app, skills)
    roots = [("project", d / rel) for d in chain for rel in (".agents/skills", ".codex/skills")]
    if not args.no_user:
        roots.extend([("user", Path.home() / ".agents/skills"),
                      ("user", Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "skills")])
    for folder in args.library:
        if not folder.is_dir():
            raise ValueError(f"Không có thư viện {folder}")
        roots.append(("library", folder.resolve()))
    roots.append(("library", ROOT / "skills"))
    candidates = discover(roots)
    installed = {name for name, items in candidates.items() if items[0][0] == "project"}
    selected, mode, rows = select(args, app, options, profiles, skills, installed)
    session = session_snapshot(args.session, app)
    git_paths = [p.relative_to(base).as_posix() for k, p in roots if k == "project" and p.is_dir()]
    head = tree(base, "HEAD", *git_paths) if (base / ".git").exists() and git_paths else None
    for name, row in rows.items():
        spec = skills[name]
        if spec.get("project_repo"):
            require_project(base, spec["project_repo"], args.github_ssh_alias)
        source = catalog["sources"][spec["source"]]
        row["source"] = {"repo": source["repo"], "path": source["path"].format(name=name),
                         "ref": spec.get("tree") or source.get("ref"),
                         "scope": spec.get("scope", source["scope"])}
        try:
            inspect(name, row, spec, candidates.get(name, []), (app, base, head, options, session, args))
        except (OSError, UnicodeError, RuntimeError) as exc:
            row.update(status="BROKEN", issues=[str(exc)])
    failed = [k for k, v in rows.items() if v["level"] == "required" and v["status"] != "FILES"]
    return {"project": str(app), "profiles": selected, "execution": mode,
            "session_checked": session is not None, "skills": rows, "failed": failed}


def display(report, verbose):
    print(report["project"], "·", ", ".join(report["profiles"]) or "theo tên",
          "·", report["execution"])
    for name, row in report["skills"].items():
        parts = [row["level"], row.get("scope") or "—"]
        if row["manual"]:
            parts.append("chỉ gọi tay")
        if row.get("session") not in (None, "unknown"):
            parts.append("phiên=" + row["session"])
        if row.get("linked"):
            parts.append("liên kết máy")
        if row.get("head_gaps"):
            parts.append(f"{len(row['head_gaps'])} tệp khác hoặc thiếu trong HEAD")
        if row.get("scope") == "project" and row.get("head_gaps") is None:
            parts.append("chưa kiểm tra được HEAD")
        print(f"[{row['status']}] {name} ({', '.join(parts)})")
        for notice in row["issues"]:
            print("  -", notice)
        if verbose:
            print("  Từ", ", ".join(row["reasons"]), "·", row.get("path") or "—")
            for p in row.get("alternatives", []):
                print("  Cùng tên:", p)
            for p in row.get("head_gaps") or []:
                print("  Khác HEAD:", p)
        if verbose or name in ("graphify", "impeccable"):
            for tool, value in row.get("tools", {}).items():
                print(f"  {tool} = {value}")
    print(f"{len(report['failed'])} mục bắt buộc cần kiểm tra thêm. FILES chỉ xác nhận tệp.")
    if not report["session_checked"]:
        print("Chưa đối chiếu phiên agent. CLI và engine chỉ được chạy khi chỉ định tệp kiểm tra.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path.cwd(), help="Thư mục ứng dụng đích")
    parser.add_argument("--profile", action="append", help="Chọn bộ, có thể lặp")
    parser.add_argument("--skill", action="append", default=[], help="Kiểm tra theo tên, có thể lặp")
    parser.add_argument("--execution", choices=["self", "delegated"], help="Nhánh kiểm tra kế hoạch")
    parser.add_argument("--library", type=Path, action="append", default=[], help="Thư mục chứa các skill")
    parser.add_argument("--no-user", action="store_true", help="Bỏ qua skill dùng chung")
    parser.add_argument("--github-ssh-alias", help="Bí danh SSH đã xác minh trỏ tới GitHub trên máy này")
    parser.add_argument("--session", type=Path, help="Tệp JSON kết quả skills/list")
    parser.add_argument("--portable", action="store_true", help="Yêu cầu tệp nằm trong HEAD dự án")
    parser.add_argument("--graphify-cli", type=Path, help="Tệp CLI tin cậy để chạy --version")
    parser.add_argument("--impeccable-bin", type=Path, help="Tệp engine gốc để chạy engine-probe")
    parser.add_argument("--json", action="store_true", help="In kết quả JSON")
    parser.add_argument("--verbose", action="store_true", help="Hiện đường dẫn, lý do và tệp lệch")
    args = parser.parse_args()
    try:
        report = check(args)
    except (ValueError, OSError, KeyError, TypeError, AttributeError, RuntimeError) as exc:
        parser.error(str(exc))
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        display(report, args.verbose)
    return int(bool(report["failed"]))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
