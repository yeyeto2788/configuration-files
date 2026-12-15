# Macro Deck

**Description:** [Macro Deck](https://macrodeck.org) 3 profile: the button deck used from the
browser and from the TomTom START 40 panel (folders Home, Media, Applications, Firefox,
VS Code, FreeCAD, Utilities, Automations).

## Source / Version

- Type: software
- Firmware/App version: Macro Deck host 3.1.1 (Windows)
- Last updated: 2026-12-16

## Files

| File | Description |
| ---- | ----------- |
| `Home.macroDeckProfile` | The host's own profile export: folders, widgets, flows and the icons they use. Exported without secrets. |
| `content.json` | The JSON inside that export, indented, to review changes in diffs. Not needed to restore. |
| `bound_variables.json` | Integration variables bound from a catalog (Home Assistant entities and attributes). The profile export does not contain them. |
| `user_variables.json` | Variables created by hand or written by flows (`media_playing`). |
| `automations.json` | Automations, with their flows ("Media playing"). Not in the profile export. |
| `focus_rules.json` | Folders the host opens on the TomTom while an application is in front. Not in the profile export. |
| `backup.py` | Re-creates the files above from a running host. |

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
   overwrites `Home.macroDeckProfile`, `content.json`, `bound_variables.json`,
   `user_variables.json`, `automations.json` and `focus_rules.json`.
4. Review what changed with `git diff -- "*.json"`. Check that no
   secret slipped in: the export is made with `includeSecrets: false`, and
   `"secrets": []` in `content.json` must stay empty.
5. Commit the six files together:

   ```sh
   git add Home.macroDeckProfile *.json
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
5. Create the variables in `user_variables.json` (`POST /api/variables` with
   `{name, type, scope, value}`); the Media buttons read `media_playing`.
6. Recreate `automations.json` (`POST /api/automations` with `{name, description, flows}`,
   `flows` as a JSON string).
7. Recreate `focus_rules.json`: for each entry `PUT /api/folders/{folderId}/focus-rules` with
   `{enabled, applicationIdentity, identityKind, deviceId, returnOnFocusLoss}`. Folder and device
   ids change on a new install: look them up by `folderName` / `deviceName`.

## Notes

- Windows-only parts: application paths (VS Code, FreeCAD, Firefox, LocalSend) and the
  Deskflow restart, which runs the scheduled task `MacroDeck\RestartDeskflow` when it exists
  (no UAC prompt) and otherwise asks for elevation. Pressing keys in the UAC prompt from a flow
  does not work: Windows shows it on the secure desktop, out of reach of other programs. Create the task once
  with [`../deskflow/restart_task.ps1`](../deskflow/README.md) (steps and checks there).
- Calculator (Utilities) on Windows: the Calculator is a Store (UWP) app. `calc.exe` only
  starts it and exits, and its window belongs to `ApplicationFrameHost`, so "launch
  application" with focus cannot bring it to the front. The button runs Windows PowerShell 5.1:
  it opens `shell:AppsFolder\Microsoft.WindowsCalculator_8wekyb3d8bbwe!App`, waits for the
  window, then calls `SetForegroundWindow` after a synthetic Alt key press (which lifts
  Windows' foreground lock), retrying until it stays in front. Checked with
  `GetForegroundWindow`: in front at about 2.7 s on a cold start, at once when already open.
  The host's `system_focused_app` does not always notice that change.
- Utilities: Shut down and Restart ask first on the device that was pressed (the system
  "ask question" action, Yes/No). They run only on Yes; No, Close or no answer in 30 s does
  nothing. Close app sends Alt+F4 (Windows, Linux) or Cmd+Q (macOS) to the focused window. The
  Brightness slider sets the user variable `display_brightness` (0-100); the "Display
  brightness" automation applies it on every change. Windows uses WMI and only the built-in
  screen. Linux uses `brightnessctl` or `xbacklight`, and macOS the Homebrew `brightness` tool
  (both untested). The slider does not follow changes made with the keyboard.
- Automations that ask on the TomTom (each question has its own `*_answer` / `*_outcome`
  variables, so two open questions do not mix):
  - AdGuard reminder: every 5 min it reads `switch.adguard_home_protection` into
    `adguard_state` and adds 5 to `adguard_off_minutes` while it is off. At 30 it asks to turn
    protection back on; No asks again 30 min later.
  - Break reminder: every minute with FreeCAD or VS Code in front adds 1 to `work_minutes`
    (reset while the PC is locked). At 50 it asks "Time for a break?". Yes locks the PC; No
    asks again 10 min later.
  - Copied link: copying an http(s) link outside Firefox asks whether to open it there. Yes
    opens it in a new tab and brings Firefox to the front. This needs "Watch the clipboard" on
    in the Clipboard integration settings. That setting is host configuration, not part of the
    profile, so turn it on again after a reinstall. "Show clipboard text as a variable" stays
    off. On Windows the link is opened with the "Start" mode: "Start or Focus" only focuses
    an open Firefox and drops the link.
  - TomTom home on connect: when the TomTom connects it waits 2 s and shows Home. The wait
    is needed: without it the panel's own folder report wins.
- Temperature graph (Automations) reads `house_temperature`: a user template variable with
  1 decimal that copies `ha_sensor_overall_house_temperature`. The host rounds the Home
  Assistant variable to whole degrees, and the precision of integration variables cannot be
  changed.
- "Show Macro Deck notification" (toast) reaches only the device whose button press ran it.
  From an automation it stays in the host's notification list. To reach the TomTom from an
  automation, use "Ask question" with target device (kind choose, a single "OK" choice).
- Thermostat button (Automations) is a toggle. If the target is below 20 it sets 20 °C
  without a preset (Home Assistant reports preset `none`, and the label shows "Boost 20°").
  If the target is 20 or more it sets preset comfort, which restores its 19.5. Do not send
  the temperature and the preset in the same action: Home Assistant applies the preset last,
  and it resets the target. The label uses `string.replace "none" "boost" | string.capitalize`,
  because host templates have no `if` or `?:`.
- Back buttons (every folder): a short press goes to the previous folder (FreeCAD: to the
  parent folder). A long press opens Home on the device that pressed it (change-folder with
  no device). With no history, the TomTom app sends Back to Home too.
- Home Assistant notifications on the TomTom ("HA notifications" automation). Only
  `state_changed` events from Home Assistant reach the host (the HA user is not an admin), so
  the bridge is a text helper. In HA, create `input_text.macro_deck_notify` with max length
  255, and an automation that writes JSON to it, for example for every new persistent
  notification:

  ```yaml
  triggers:
    - trigger: persistent_notification
      update_type: added
  actions:
    - action: input_text.set_value
      target: {entity_id: input_text.macro_deck_notify}
      data:
        value: >-
          {{ {'title': (trigger.notification.title or 'Home Assistant')[:60],
              'message': trigger.notification.message[:150],
              'ts': now().timestamp() | int} | to_json }}
  ```

  The `ts` field makes repeated messages still change the state. Macro Deck shows the title and
  message with OK / Cancel on the TomTom. It skips values without a title and changes from
  unavailable/unknown (HA restarts). Notices queue one at a time; each stays open up to 9 min.
- Media folder: rewind / fast-forward jump 10 s in the playing media session (Windows system
  media session via Windows PowerShell 5.1, `playerctl position` on Linux, Spotify or Music
  through AppleScript on macOS). Verified on Windows with a test player; a player that does
  not accept position changes from the system ignores them.
- Media speaker and microphone: a short press mutes, a long press asks on the device that was
  pressed which output / microphone to use ("Now: ..." is the current one) and makes the chosen
  one the system default. No answer in 30 s changes nothing. The list is read on every long
  press into `audio_output_devices` / `audio_input_devices` (JSON with `names`, `ids` and
  `current`); the answer comes back as a position in `audio_output_index` /
  `audio_input_index`, so device names never reach a shell.
  - Windows: Core Audio through Windows PowerShell 5.1 to list, and the undocumented
    `IPolicyConfig` COM interface to set (Windows has no public API for it). It changes the
    default device and the default communications device.
  - macOS: needs `brew install switchaudio-osx`. Not tested on a Mac.
  - Linux: needs `pactl` (package `pulseaudio-utils`), with PulseAudio or PipeWire. Monitor
    sources are left out. Commands tested in WSL, not from a Linux host.
  - When the tool is missing, the list shows what to install instead of devices.
  - The TomTom panel app must be a build that draws the lists of "choose" questions (exploring-devices,
    2026-12-15 or later). Older builds show only Ok / Cancel, and Ok picks the first device.
  - An application with its own device selected in its settings keeps using that one.
- Most flows branch on `system_os` (Windows / macOS / Linux) for commands and Ctrl/Cmd. The
  shortcuts left unbranched are the same on all three (Ctrl+Tab in Firefox; Ctrl+Shift+G and
  Ctrl+` in VS Code, which macOS also binds to Control).
- App folders open by themselves: focus rules send the TomTom to the FreeCAD, VS Code or
  Firefox folder while that application is in front, and back to the previous folder when it
  loses focus. The host identifies applications by executable path on Windows and Linux and by
  bundle id on macOS. This profile has the Windows paths and the macOS bundle ids
  (`org.freecad.FreeCAD`, `com.microsoft.VSCode`, `org.mozilla.firefox`). Linux rules cannot be
  prepared from Windows: the Windows host rewrites `/usr/bin/freecad` as `C:\usr\bin\freecad`.
  On a Linux host, create them there, taking the paths from
  `GET /api/system/running-applications`. Under Wayland, focus tracking is limited.
- App buttons without a folder (LocalSend) only light up while their application is in front
  (state mapping on `system_focused_app`, with the names each OS reports).
- The "Media playing" automation polls every 3 s whether something is playing and writes
  `true`/`false` to `media_playing`; the Home Media button and the Play/Pause button turn
  green with it. Windows asks the system media sessions (Firefox/YouTube, Spotify, the
  Media Player app...; VLC does not publish one) through Windows PowerShell 5.1, because
  Macro Deck's PowerShell 7 cannot load that API. The script sets
  `$ProgressPreference` to silent: without it every run logged a host warning (PowerShell's progress
  record on stderr), one every 3 s. macOS checks for `coreaudiod` power
  assertions; Linux asks `playerctl` (MPRIS) or falls back to running PulseAudio/PipeWire
  streams. A focus rule wins over it: Firefox playing YouTube in front shows the Firefox
  folder, with the Media button lit on Home.
- Widgets carry an `i18n` map (English/Spanish labels) read by the TomTom panel app; the
  web client ignores it.
- The export's bytes change on every run even without deck changes; compare `content.json`.
