---
name: index-manager
description: Manage legal-source downloads, index builds, diagnostics and maintenance.
---

# Index Manager

## Find the active data

macOS/Linux:
```bash
"$HOME/patent-creator-venv/bin/patent-creator" health
```

Windows PowerShell:
```powershell
& "$HOME\patent-creator-venv\Scripts\patent-creator.exe" health
```

Read the Storage paths. Defaults are under `$HOME/.local/share/claude-patent-creator/data` on macOS/Linux and `$env:APPDATA\claude-patent-creator\data` on Windows. `PATENT_DATA_DIR` or existing legacy data can change these locations.

## Download and build

macOS/Linux:
```bash
"$HOME/patent-creator-venv/bin/patent-creator" setup --rebuild
```

Windows PowerShell:
```powershell
& "$HOME\patent-creator-venv\Scripts\patent-creator.exe" setup --rebuild
```

Setup downloads missing sources and reprocesses the current files. It does not replace existing PDFs with newer legal editions. For an edition change, obtain the intended official files, verify their editions, replace the relevant files in the reported PDF directory and rebuild. Back up source and index directories before replacing them. A missing PDF can coexist with a usable index after source cleanup, but it must be restored before rebuilding.

## Memory and speed

Build time varies with the machine and corpus. Batch size is configurable:

macOS/Linux:
```bash
"$HOME/patent-creator-venv/bin/patent-creator" config set PATENT_EMBED_BATCH_SIZE 16
```

Windows PowerShell:
```powershell
& "$HOME\patent-creator-venv\Scripts\patent-creator.exe" config set PATENT_EMBED_BATCH_SIZE 16
```

Use 8 if 16 still runs out of memory. Remove the override with `config unset PATENT_EMBED_BATCH_SIZE` to restore the automatic default (256 on CUDA, 32 otherwise). To use CPU, save `PATENT_MPEP_DEVICE` as `cpu` with `config set`; remove it with `config unset PATENT_MPEP_DEVICE` when finished. Restart the build after changing settings.

## Verify

Run `health` with the installed CLI as above. It should report an index and chunk count; resolve any rebuild warnings. Then ask Claude Code to search MPEP for claim definiteness and inspect the source/page references. A successful rebuild is not evidence that the legal text is the latest edition.

To back up the index, copy the index folder that `health` reports. Keep the backup until searches work against the rebuilt index.
