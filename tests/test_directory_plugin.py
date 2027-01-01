"""directory-plugin/ is built from the full plugin, and holds only what Claude's
plugin directory accepts from an organization it hasn't Verified."""

import importlib.util
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "directory-plugin"

spec = importlib.util.spec_from_file_location("build_directory_plugin", ROOT / "scripts" / "build_directory_plugin.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


def files(root):
    return {p.relative_to(root).as_posix(): p.read_bytes().replace(b"\r\n", b"\n")
            for p in root.rglob("*") if p.is_file()}


def texts():
    return {k: v.decode("utf-8") for k, v in files(PLUGIN).items() if not k.endswith(".png")}


def test_committed_copy_is_current(tmp_path):
    builder.build(tmp_path / "out")
    stale = files(tmp_path / "out") != files(PLUGIN)
    assert not stale, "Run: python scripts/build_directory_plugin.py"


def test_build_never_deletes_another_folder(tmp_path):
    keep = tmp_path / "keep.txt"
    keep.write_text("x", encoding="utf-8")
    with pytest.raises(SystemExit):
        builder.build(tmp_path)
    assert keep.exists()


def test_only_text_and_images_under_the_size_limit():
    names = files(PLUGIN)
    assert not [n for n in names if not n.endswith((".md", ".json", ".png")) and n != "LICENSE"]
    assert not [n for n in names if Path(n).name.lower() in {"claude.md", "agents.md", "hooks.json", ".mcp.json"}]
    assert sum(len(t.encode()) for t in texts().values()) < 500 * 1024
    assert "hooks" not in json.loads(names[".claude-plugin/plugin.json"])


def test_frontmatter_has_only_allowed_keys():
    for name, text in texts().items():
        kind = name.split("/")[0]
        if kind not in builder.KEYS or (kind == "skills" and not name.endswith("SKILL.md")):
            continue
        head = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL).group(1)
        assert {line.split(":")[0] for line in head.splitlines()} <= set(builder.KEYS[kind]), name


def test_no_installs_inline_programs_or_missing_files():
    bad = re.compile(r"pip3? install|-m pip|git\+https|choco install|apt install|brew install|\bnpx\b|\buvx\b"
                     r"|curl |wget |python(\.exe)?\" -c|sys\.path|os\.environ|\$\{?[A-Z_]*(KEY|TOKEN|SECRET)\b|(^|\s)!`",
                     re.MULTILINE)
    for name, text in texts().items():
        assert not bad.search(text), (name, bad.search(text).group(0))
        for path in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+)", text):
            assert (PLUGIN / path.rstrip(".")).exists(), (name, path)
