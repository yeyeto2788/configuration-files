# Macro Deck

**Description:** [Macro Deck](https://macrodeck.org) 3 profile: the button deck used from the
browser and from the TomTom START 40 panel (folders Home, Media, Applications, Firefox,
FreeCAD, Utilities, Automations).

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

With the host running:

```sh
MD_USER=<user> MD_PASS=<password> python backup.py            # default host http://127.0.0.1:8193
```

Pass the credentials only through the environment. The script logs in, exports every profile
with `POST /api/profiles/{id}/export` (`includeIcons: true`, `includeSecrets: false`) and
lists the bound variables from `GET /api/variables`. The same export is available in the web
admin under Profiles > Export.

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
  (no UAC prompt) and otherwise asks for elevation. Create the task once from an elevated
  PowerShell:
  `schtasks /Create /TN "MacroDeck\RestartDeskflow" /TR "powershell -NoProfile -WindowStyle Hidden -Command Restart-Service -Name Deskflow -Force" /SC ONCE /SD 01/01/2030 /ST 00:00 /RL HIGHEST /F`
- Most flows branch on `system_os` (Windows / macOS / Linux) for commands and Ctrl/Cmd.
- Widgets carry an `i18n` map (English/Spanish labels) read by the TomTom panel app; the
  web client ignores it.
- The export's bytes change on every run even without deck changes; compare `content.json`.
