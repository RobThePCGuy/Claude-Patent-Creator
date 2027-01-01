"""patent-creator/ is the plugin for Claude's plugin directory. From an
organization it hasn't Verified, the directory accepts only text and images,
and refuses steps that install software or add an undeclared MCP server."""

import json
import re
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "patent-creator"
FILES = {p.relative_to(PLUGIN).as_posix(): p for p in PLUGIN.rglob("*") if p.is_file()}
TEXT = {name: p.read_text(encoding="utf-8") for name, p in FILES.items() if not name.endswith(".png")}


def test_only_text_and_images():
    assert not [n for n in FILES if not n.endswith((".md", ".json", ".png")) and n != "LICENSE"]
    assert not [n for n in FILES if Path(n).name.lower() in {"claude.md", "agents.md", "hooks.json", ".mcp.json"}]
    assert not {"hooks", "mcpServers"} & set(json.loads(TEXT[".claude-plugin/plugin.json"]))


def test_skills_have_only_a_name_and_description():
    skills = [n for n in TEXT if n.endswith("SKILL.md")]
    assert skills
    for name in skills:
        head = re.match(r"---\n(.*?)\n---\n", TEXT[name], re.DOTALL).group(1)
        assert [line.split(":")[0] for line in head.splitlines()] == ["name", "description"], name
        assert f"name: {Path(name).parent.name}\n" in head + "\n", name


def test_nothing_to_install_or_connect():
    bad = re.compile(r"\bMCP\b|mcp_|pip install|git\+|\bnpx\b|\bbrew\b|quick-start|API_KEY|SerpApi|BigQuery"
                     r"|patent-creator (setup|health|config)|search_[a-z_]+\(?|check_[a-z_]+|```", re.IGNORECASE)
    for name, text in TEXT.items():
        found = bad.search(text)
        assert not found, (name, found.group(0))


def test_named_skills_and_files_exist():
    for name, text in TEXT.items():
        for skill in re.findall(r"the ([a-z]+(?:-[a-z]+)+) skill", text):
            assert f"skills/{skill}/SKILL.md" in FILES, (name, skill)
        for ref in re.findall(r"`(references/[\w.-]+)`", text):
            assert (FILES[name].parent / ref).exists(), (name, ref)
