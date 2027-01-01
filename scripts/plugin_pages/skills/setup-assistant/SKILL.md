---
name: setup-assistant
description: Guides through installing, configuring and checking the Patent Creator tools that this plugin's searches and checks need.
---

# Setup Assistant

The searches and automated checks come from the Patent Creator tools, a separate program that runs on the user's computer as an MCP server. This plugin doesn't install it.

## Check first

If tools such as `search_mpep` and `check_google_patents_status` are available, the tools are installed and connected. Run one search ("claim definiteness") to confirm, and skip to "Patent search".

If they aren't available, tell the user that the tools aren't installed or connected. Don't pretend a search or a check ran.

## Install

Send the user to the project's own instructions, which are the tested path for Mac, Windows and Linux: https://github.com/RobThePCGuy/Claude-Patent-Creator#quick-start

They need Step 1 only. This plugin takes the place of Step 2. Tell them what to expect:

- Python 3.10 to 3.13, about 5 GB of free disk space and 8 GB of memory
- 5 to 45 minutes for setup, longest on a computer without an NVIDIA graphics card
- Claude Code has to be quit and reopened at the end

For someone who doesn't want a terminal, suggest Patent Creator Studio, the free desktop app: https://github.com/PatentCreatorStudio/Patent-Creator-Studio/releases

## Check the install

macOS/Linux:
```bash
"$HOME/patent-creator-venv/bin/patent-creator" health
```

Windows PowerShell:
```powershell
& "$HOME\patent-creator-venv\Scripts\patent-creator.exe" health
```

`verify-config` in place of `health` rechecks the connection to Claude Code. Setup is complete when the index is built and Claude Code can run an MPEP search that returns source references.

## Patent search

Rule searches, claim checks and drafting work without a key. Patent search needs one provider:

- **SerpApi (Google Patents)**, recommended. Check it with `check_google_patents_status`.
- **EPO OPS**, free from the European Patent Office. Check it with `check_epo_api_status`.
- **BigQuery**, optional. Follow `/configure-bigquery`.

The user saves keys in their own terminal, following Step 3 of the Quick Start. Never ask for a key in chat and never write one out. Claude Code has to be restarted after a key is saved.

If no provider is ready, say that patent search isn't set up. Don't present BigQuery as a failure or a required step.

## Filing information

Read `${CLAUDE_PLUGIN_ROOT}/skills/setup-assistant/filing-reference.md` before giving filing instructions.
