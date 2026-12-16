# LightBurn

**Description:** LightBurn preferences backup, used to control the
[Sculpfun S9 laser engraver](../README.md). Kept alongside the machine rather than under
`software/` since this config is specific to this one laser, not a general-purpose tool
install.

## Source / Version

- Type: software (machine-specific)
- Firmware/App version: LightBurn (preferences dated 2022-10-07)
- Last updated: 2026-12-16

## Files

| File | Description |
| ---- | ----------- |
| `20221007.lbprefs` | Full LightBurn preferences export (devices, cut settings, UI layout), with the finish position edited by hand (see Notes). |

## Backup

In LightBurn: `Edit > Preferences`, then export/copy the `.lbprefs` file from
LightBurn's settings folder (`%APPDATA%\LightBurn` on Windows,
`~/.config/LightBurn` on Linux).

## Restore

1. Install LightBurn.
2. Close LightBurn, replace its `.lbprefs` file with the one from this folder.
3. Restart LightBurn and verify the laser device and cut settings loaded correctly.

## Notes

This backup is from 2022 and may not match the LightBurn in use today. Do not restore it over a
working LightBurn. TODO: export the current preferences.

Edited on 2026-12-16, not tested on the machine. `HomeOnStartup` went from false to true, because
the laser homes when LightBurn connects. `UserFinishX` / `UserFinishY` went from 0, 0 to
-3, -397, so that the head returns to the homing corner after a job. They now match `UserOriginX` /
`UserOriginY`, which already had those values. They assume a 400mm Y travel and a 3mm pull-off:
check them
before the first job as described in
[the laser README](../README.md#where-each-job-starts-and-ends), or the head may hit the frame.

`Start From: User Origin` and the bottom right `Job Origin` were not identified in this file, so
choose them in LightBurn after restoring. The full steps are in
[the laser README](../README.md#starting-jobs-from-the-homing-corner).

Filename is the export date (`YYYYMMDD.lbprefs`); keep that convention for future
backups so history is easy to track.
