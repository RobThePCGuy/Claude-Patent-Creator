"""Build directory-plugin/, the copy of the plugin that Claude's plugin
directory accepts.

From an organization it hasn't Verified, the directory refuses hooks, scripts,
install commands, tool grants and unlisted frontmatter keys. The full plugin at
the repository root has all of them, so this writes a text-only copy from the
same skills, agents and commands. Files in scripts/directory_plugin/ replace
the ones that can't be adapted line by line.

Usage: python scripts/build_directory_plugin.py
Run it after changing skills/, agents/, commands/ or the plugin version.
tests/test_directory_plugin.py fails when the committed copy is out of date.
"""

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OVERRIDES = ROOT / "scripts" / "directory_plugin"
OUTPUT = ROOT / "directory-plugin"

KEYS = {
    "skills": ("name", "description"),
    "agents": ("name", "description", "model"),
    "commands": ("description", "argument-hint"),
}

GRAPHVIZ = "Install Graphviz from its own download page: https://graphviz.org/download/"
MODULE_PATH = "   import os\n   import sys\n   sys.path.insert(0, os.environ.get('CLAUDE_PLUGIN_ROOT', '.'))\n"
GRAPHVIZ_LIST = (
    "   - Windows: `choco install graphviz`\n"
    "   - Linux: `sudo apt install graphviz`\n"
    "   - Mac: `brew install graphviz`\n"
)

# Exact text to change, by file. A passage that is no longer there stops the
# build, so an edit to the full plugin can't slip past unnoticed.
KEY_HELP = (
    "with the installed CLI's `config set` command as shown in `/setup-patent-system`.",
    "in your own terminal, following Step 3 of the Quick Start: https://github.com/RobThePCGuy/Claude-Patent-Creator#quick-start",
)
EDITS = {
    "skills/patent-diagram-generator/SKILL.md": [
        (re.compile(r"This skill requires Graphviz to be installed:\n.*?(?=## How to Use)", re.DOTALL),
         f"This skill requires Graphviz. {GRAPHVIZ}\n\n"),
        (MODULE_PATH, ""),
        ('3. Verify Python package: `"$HOME/patent-creator-venv/bin/python" -m pip show graphviz`\n4. Test', "3. Test"),
    ],
    "skills/patent-claims-analyzer/SKILL.md": [
        ("**Location**: `${CLAUDE_PLUGIN_ROOT}/mcp_server/claims_analyzer.py` (plugin source; the pip-installed"
         " module is `mcp_server.claims_analyzer`)",
         "**Location**: `mcp_server.claims_analyzer`, installed with the Patent Creator tools"),
        (MODULE_PATH, ""),
    ],
    "skills/bigquery-patent-search/SKILL.md": [(MODULE_PATH, "")],
    "commands/create-patent.md": [(GRAPHVIZ_LIST, f"   - {GRAPHVIZ}\n"), KEY_HELP],
    "commands/create-epo-patent.md": [(GRAPHVIZ_LIST, f"   - {GRAPHVIZ}\n"), KEY_HELP],
    "commands/review-claims.md": [
        ("- Access to ${CLAUDE_PLUGIN_ROOT}\n- Claims analyzer module", "- The Patent Creator tools, installed"),
    ],
    "skills/index-manager/SKILL.md": [
        (re.compile(r"For a directory listing that resolves.*?(?=## Download and build)", re.DOTALL), ""),
        (re.compile(r"For an optional backup without shell-specific.*?(?=Keep the backup)", re.DOTALL),
         "To back up the index, copy the index folder that `health` reports. "),
    ],
}


def frontmatter(text: str, kind: str, path: str) -> str:
    """Keep only the allowed top-level keys, each as one plain line."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        raise SystemExit(f"{path}: no frontmatter")
    kept = []
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(":")
        if not sep or line[0].isspace() or key not in KEYS[kind]:
            continue
        value = value.strip()
        if not value or value[0] in "|>":
            raise SystemExit(f"{path}: write {key} on one line")
        if value[0] in "[{":
            value = json.dumps(value)
        kept.append(f"{key}: {value}")
    return "---\n" + "\n".join(kept) + "\n---\n" + text[m.end():]


def adapt(path: str, text: str) -> str:
    kind, *rest = path.split("/")
    if kind != "skills" or rest[-1] == "SKILL.md":
        text = frontmatter(text, kind, path)
    for old, new in EDITS.get(path, []):
        found = len(old.findall(text)) if isinstance(old, re.Pattern) else text.count(old)
        if found != 1:
            raise SystemExit(f"{path}: expected one match, found {found}, for: {old!r:.120}")
        text = old.sub(lambda _m, new=new: new, text) if isinstance(old, re.Pattern) else text.replace(old, new)
    return text


def build(out: Path = OUTPUT) -> None:
    """Replace directory-plugin/. Any other folder must not exist yet, so a
    wrong path can't delete anything."""
    if out.exists():
        if out != OUTPUT:
            raise SystemExit(f"{out} already exists")
        shutil.rmtree(out)
    (out / ".claude-plugin").mkdir(parents=True)
    for name in ("plugin.json", "icon.png"):
        shutil.copyfile(ROOT / ".claude-plugin" / name, out / ".claude-plugin" / name)
    shutil.copyfile(ROOT / "LICENSE", out / "LICENSE")

    def write(rel: str, text: str) -> None:
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="\n")

    write("README.md", (OVERRIDES / "README.md").read_text(encoding="utf-8"))
    for kind in KEYS:
        for src in sorted((ROOT / kind).rglob("*.md")):
            rel = src.relative_to(ROOT).as_posix()
            override = OVERRIDES / rel
            write(rel, override.read_text(encoding="utf-8") if override.exists()
                  else adapt(rel, src.read_text(encoding="utf-8")))


if __name__ == "__main__":
    build()
