---
name: troubleshooting-assistant
description: Diagnose connection, search, graphics card and index failures in the Patent Creator tools.
---

# Troubleshooting Assistant

Record the exact error and reproduce the smallest failing operation. Check the installed tools before changing configuration.

macOS/Linux:
```bash
"$HOME/patent-creator-venv/bin/patent-creator" health
"$HOME/patent-creator-venv/bin/patent-creator" verify-config
```

Windows PowerShell:
```powershell
& "$HOME\patent-creator-venv\Scripts\patent-creator.exe" health
& "$HOME\patent-creator-venv\Scripts\patent-creator.exe" verify-config
```

If the program isn't there, the tools aren't installed. Follow the **Setup Assistant** skill. Check registration with `claude mcp list`. After a repair, restart Claude Code and try the failing operation again.

## Repairs

- **Import or dependency failure:** update the tools by following the project's own instructions: https://github.com/RobThePCGuy/Claude-Patent-Creator#quick-start
- **Missing or damaged index:** follow the **Index Manager** skill. Rebuilding doesn't update the rulebook editions.
- **Graphics card failure:** follow https://github.com/RobThePCGuy/Claude-Patent-Creator/blob/main/docs/GPU_SETUP.md. Don't choose a CUDA build without checking the card.
- **Out of memory while building:** save `PATENT_EMBED_BATCH_SIZE` as 16 or 8 with `config set`, then retry. Saving `PATENT_MPEP_DEVICE` as `cpu` uses the processor instead.
- **SerpApi failure:** call `check_google_patents_status`. Check the saved setting and the monthly limit without printing the key.
- **EPO failure:** call `check_epo_api_status`.
- **BigQuery failure:** only if the user wants this provider, follow `/configure-bigquery`.
- **Poor search results:** read the returned source text, vary the query, and tell "no matches" apart from a service failure.

For more detail, save `PATENT_LOG_LEVEL` as `DEBUG` with `config set` and restart Claude Code. `config unset PATENT_LOG_LEVEL` puts it back. Keep keys out of anything the user shares.

Still broken? Point the user to https://github.com/RobThePCGuy/Claude-Patent-Creator/issues with the exact error and the `health` output.
