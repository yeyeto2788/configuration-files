# Macro Deck

**Description:** [Macro Deck](https://macrodeck.org) 3 profile: the button deck used from the
browser and from the TomTom START 40 panel (folders Home, Media, Applications, Firefox,
VS Code, FreeCAD, Utilities, Automations).

## Source / Version

- Type: software
- Firmware/App version: Macro Deck host 3.1.1 (Windows)
- Last updated: 2026-12-09

## Files

| File | Description |
| ---- | ----------- |
| `Home.macroDeckProfile` | The host's own profile export: folders, widgets, flows and the icons they use. Exported without secrets. |
| `content.json` | The JSON inside that export, indented, to review changes in diffs. Not needed to restore. |
| `bound_variables.json` | Integration variables bound from a catalog (Home Assistant entities and attributes). The profile export does not contain them. |
| `backup.py` | Re-creates the three files above from a running host. |

## Backup

Refresh the backup whenever the deck changes (new buttons, folders, icons, bound variables).

Requirements: Python 3 (standard library only), the Macro Deck host running on this PC, and
an admin account of the host (the one used to log in to its web admin).

1. Open a terminal in this folder (`software/macro_deck`).
2. Run the script, passing the credentials as environment variables so they are not saved in
   the shell history file or in the repository:

   PowerShell:

   ```powershell
   $env:MD_USER = "<user>"; $env:MD_PASS = Read-Host "Macro Deck password"
   python backup.py
   Remove-Item Env:MD_PASS
   ```

   Git Bash / Linux / macOS:

   ```sh
   read -rp "Macro Deck user: " MD_USER; read -rsp "Macro Deck password: " MD_PASS; echo
   MD_USER="$MD_USER" MD_PASS="$MD_PASS" python backup.py
   ```

   The host defaults to `http://127.0.0.1:8193`; for another one add
   `--host http://<address>:<port>`.

3. The script prints the profile it exported and the number of bound variables, for example
   `profile Home -> Home.macroDeckProfile 240788 bytes` and `bound variables 7`. It
   overwrites `Home.macroDeckProfile`, `content.json` and `bound_variables.json`.
4. Review what changed with `git diff -- content.json bound_variables.json`. Check that no
   secret slipped in: the export is made with `includeSecrets: false`, and
   `"secrets": []` in `content.json` must stay empty.
5. Commit the three files together:

   ```sh
   git add Home.macroDeckProfile content.json bound_variables.json
   git commit -m "chore(macro_deck): refresh profile backup"
   ```

What the script does: it logs in with `POST /api/auth/login` (admin scope), exports every
profile with `POST /api/profiles/{id}/export` (`includeIcons: true`, `includeSecrets: false`)
and lists the variables bound from integration catalogs (`GET /api/variables`, entries with a
`dynamicResourceId`).

Without the script: in the web admin open Profiles, choose Export on the profile with icons
included and secrets excluded, and save the file here as `Home.macroDeckProfile`. The bound
variables then have to be copied by hand from the Variables page.

## Restore

1. Install Macro Deck and finish its setup.
2. Configure the integrations the profile uses: Home Assistant (URL and access token), Weather
   (location). Their credentials are not in the backup.
3. Bind the variables in `bound_variables.json` again: in Variables > add from catalog, or
   `POST /api/variables/catalog/bind` with `{integrationId, resourceId, name, type}` for each
   entry. Graphs and buttons refer to them by `name`.
4. Import `Home.macroDeckProfile` in Profiles > Import (or `POST /api/profiles/import`).

## Notes

- Windows-only parts: application paths (VS Code, FreeCAD, Firefox, LocalSend) and the
  Deskflow restart, which runs the scheduled task `MacroDeck\RestartDeskflow` when it exists
  (no UAC prompt) and otherwise asks for elevation. Pressing keys in the UAC prompt from a flow
  does not work: Windows shows it on the secure desktop, out of reach of other programs. Create the task once from an elevated
  PowerShell:
  `schtasks /Create /TN "MacroDeck\RestartDeskflow" /TR "powershell -NoProfile -WindowStyle Hidden -Command Restart-Service -Name Deskflow -Force" /SC ONCE /SD 01/01/2030 /ST 00:00 /RL HIGHEST /F`
- Most flows branch on `system_os` (Windows / macOS / Linux) for commands and Ctrl/Cmd.
- Widgets carry an `i18n` map (English/Spanish labels) read by the TomTom panel app; the
  web client ignores it.
- The export's bytes change on every run even without deck changes; compare `content.json`.
