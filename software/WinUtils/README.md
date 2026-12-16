# WinUtils

**Description:** Config presets for [Chris Titus Tech's WinUtil](https://github.com/ChrisTitusTech/winutil),
used to script Windows app installs/tweaks after a fresh setup.

## Source / Version

- Type: software
- Firmware/App version: WinUtil, current flat-array config schema (IDs checked against release 26.12.13)
- Last updated: 2026-12-16

## Files

| File | Description |
| ---- | ----------- |
| `basic.json` | Minimal set: AnyDesk, FoxPDF Reader, LibreOffice, PDF24 Creator, VLC, plus NFS/Hyper-V/WSL features and a handful of privacy/cleanup tweaks. |
| `basic_personal.json` | Fuller personal set, superset of `basic.json`'s apps: adds Angry IP Scanner, Bitwarden, Chromium, Deskflow, Edge, Firefox, Git, Go, LocalSend, NAPS2, Node.js LTS, PowerShell, PuTTY, Rufus, Telegram, Windows Terminal, uv, VS Code, VSCodium, plus its own tweak selection. |

## Backup

Both files are flat JSON arrays of WinUtil checkbox IDs (`WPFInstall*`, `WPFFeature*`,
`WPFTweaks*`, `WPFAppx*`), the current WinUtil export format. Export via WinUtil's config
export option, or edit the JSON directly (keep `basic.json`'s app list a subset of
`basic_personal.json`'s when both should include the same app).

## Restore

1. Run WinUtil (`irm christitus.com/win | iex` in an elevated PowerShell).
2. Use its config import option and point it at `basic.json` or `basic_personal.json`.
3. Run the install and the tweaks.
4. The `WPFAppx*` entries are Store apps to remove: use the AppX removal action, not the AppX
   install one, which would install them.

## Notes

`basic.json` is the baseline for any machine; `basic_personal.json` is the superset used
on personal machines. Both were re-exported/converted to WinUtil's current flat-array
schema on 2026-09-14, so the earlier legacy-schema staleness note no longer applies.
Re-check periodically against WinUtil's current app/tweak IDs, since they can still be
renamed or retired between releases.

One retired ID is enough for WinUtil to reject the whole file on import ("Unknown selection
key"). On 2026-12-16 both files were checked with the validation code of WinUtil 26.12.13: the
previous versions failed and the current ones pass. What replaced each retired ID:

| Retired ID | Replaced by |
| ---------- | ----------- |
| `WPFTweaksRemoveHome`, `WPFTweaksRemoveGallery` | `WPFTweaksRemoveHomeAndGallery` |
| `WPFTweaksPowershell7Tele` | `WPFTweaksTelemetry`, which is broader: it disables Windows telemetry too. |
| `WPFTweaksRemoveCopilot` | `WPFAppx*` entries for Copilot and Microsoft 365. The old tweak also removed the `CoreAI` package; only the much broader `WPFTweaksWindowsAI` targets Windows AI features now. |
| `WPFTweaksDeBloat` | The `WPFAppx*` entries of the same 19 apps it removed. |
| `WPFTweaksDVR` | Nothing, no equivalent. |
| `WPFInstallflameshot` | Nothing, no longer in the catalog. |
