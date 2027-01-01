---
description: Check that the Patent Creator tools are installed, connected and working
---

# Test Patent Creator

1. Run `health`.

   macOS/Linux:
   ```bash
   "$HOME/patent-creator-venv/bin/patent-creator" health
   ```

   Windows PowerShell:
   ```powershell
   & "$HOME\patent-creator-venv\Scripts\patent-creator.exe" health
   ```

2. Run one MPEP search for "claim definiteness" and confirm that it returns source references.
3. Run `review_patent_claims` on a short sample claim and confirm that it returns a report.
4. Call `check_google_patents_status`, `check_epo_api_status` and `check_diagram_tools_status`. A provider that isn't set up is a skip, not a failure. Live patent searches use the provider's monthly allowance, so ask before running one.

Report what passed, what failed with its exact error, and what was skipped. If something fails, follow the **Troubleshooting Assistant** skill.
