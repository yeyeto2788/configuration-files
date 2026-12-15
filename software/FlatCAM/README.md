# FlatCAM

**Description:** FlatCAM configuration and shell-script workflows for turning PCB
gerber/excellon files into G-code for isolation milling and cutout.

## Source / Version

- Type: software
- Firmware/App version: classic FlatCAM 8.5 format (exact installed version unknown)
- Last updated: 2026-12-16

## Files

| File | Description |
| ---- | ----------- |
| `Docs/current_configuration/defaults.json` | The configuration in use (classic): millimetres, saved 605 times. |
| `flatcam_beta_8.994.FlatConfig` | Preferences to import in FlatCAM Beta 8.994. Written by hand, not exported from it. |
| `defaults.json` | Close to the factory defaults: inches, saved 12 times. |
| `Docs/images/` | Screenshots referenced in this documentation. |

## Backup

Close FlatCAM and copy `defaults.json` from its data folder: `%APPDATA%\FlatCAM\` on Windows,
`~/.FlatCAM/` on Linux and macOS.

## Restore

Classic FlatCAM has no import option: close it and copy
`Docs/current_configuration/defaults.json` to the data folder above, as `defaults.json`.

Use the top-level `defaults.json` only to go back to near-factory settings, and mind that it sets
the units to inches. Apart from units, the two differ only in window size, the Excellon zeros
setting (`T` / `L`), multicoloured Gerbers and usage statistics.

For FlatCAM Beta 8.994, import `flatcam_beta_8.994.FlatConfig` with the import option of its
Preferences, check the values and save the preferences. With another version, change `version` in
the file to that one first: if it does not match, FlatCAM resets to factory values instead of
importing.

## Notes

### Moving to FlatCAM Beta

The classic configuration says millimetres, but its tool, depth and feed values are the factory
ones in inches (for example a 0.016 tool and a -0.002 cut), so they were not copied. In practice
only `units`, `excellon_zeros` and `gerber_multicolored` were customised. The machining values in
the Beta file come from the commands further down:

| Job | Values |
| --- | ------ |
| Isolation | 0.1mm tool, 3 passes, 5% overlap, cut -0.1, travel 1.0, feed 90 |
| Drilling | depth -1.6, travel 1.5, feed 60, spindle 1000 |
| Cutout | 2.0mm tool, depth -1.6 in 0.8 passes, 0.5 gaps left and right |

The general geometry values are the isolation ones. For the cutout, set feed 60, travel 1.5 and
spindle 1000 by hand. The file was checked with the loading code of 8.994, not in the program.

### Classic version

**Possibly outdated:** the shell workflow below (`FlatCAM.py --shellfile`, TCL commands
like `open_gerber`/`isolate`/`cncjob`/`geocutout`) matches classic FlatCAM (8.5, Python 2).
TODO: confirm which FlatCAM is installed and write its version above.

Checked on 2026-12-16 in the source code, not by running the program:

- The indentation of `defaults.json` does not matter: FlatCAM reads it with a standard JSON
  parser. Classic FlatCAM writes it back on a single line, so a fresh copy shows up in git as a
  full-file change; re-indent it with `python -m json.tool defaults.json` before comparing.
- FlatCAM Beta (8.99x) does not use this file. It keeps `current_defaults.FlatConfig`, and these
  backups have no `version` key, so importing one there resets the preferences to factory values.
  Use the Beta file above instead.

### How to process some basic files

#### Processing the top/bottom layer

```
python FlatCAM.py --shellfile=/path/to/file
open_gerber mygerber.gbr -outname pcb
isolate pcb -tooldia 0.1 -passes 3 -overlap 0.05 -combine 1 -outname pcb_iso
cncjob pcb_iso -z_cut -0.1 -z_move 1.0 -feedrate 90.0 -tooldia 0.1 -outname pcb_iso_cnc
write_gcode pcb_iso_cnc pcb.gcode
export_gcode pcb.gcode
```

#### Processing the drill holes

```
python FlatCAM.py --shellfile=/path/to/file
open_excellon drill.drl -outname drl
drillcncjob drl -drillz -1.6 -travelz 1.5 -feedrate 60.0 -spindlespeed 1000 -outname drl_cnc
write_gcode drl_cnc drl.gcode
```

#### Processing the PCB cutout

```
python FlatCAM.py --shellfile=/path/to/file
open_gerber cutgerber.gbr -outname cuts
isolate cuts -dia 2.0 -passes 1 -overlap 0.0 -combine 1 -outname cuts_iso
ext cuts_iso -outname cuts_iso_exterior
delete cuts_iso
geocutout cuts_iso_exterior -dia 2.0 -gapsize 0.5 -gaps lr
cncjob cuts_iso_exterior -z_cut -1.6 -z_move 1.5 -feedrate 60.0 -tooldia 2.0 -spindlespeed 1000 -multidepth true -depthperpass 0.8 -outname pcb_cuts_cnc
write_gcode pcb_cuts_cnc cuts.gcode
```

Steps for the PCB cutout, in order:

1. **Import Geometry** — open `cutgerber.gbr`: `open_gerber cutgerber.gbr -outname cuts`
2. **Generate Isolation Geometry** — produces `cuts_iso`:
   `isolate cuts -dia 2.0 -passes 1 -overlap 0.0 -combine 1 -outname cuts_iso`
3. **Generate the exterior geometry** — produces `cuts_iso_exterior`:
   `ext cuts_iso -outname cuts_iso_exterior`
4. **Create the path and cutout for the board**:
   `geocutout cuts_iso_exterior -dia 2.0 -gapsize 0.5 -gaps lr`
   (`-gaps` accepts `8|4|tb|lr|2tb|2lr`)

### TODO

- Offset for the boards:
  ```
  offset pcb -12 198
  offset cuts -12 198
  offset drl -12 198
  ```
- Slow start G-code:
  ```
  G00 Z4
  G00 X0 Y0
  S0
  M03
  S200
  G4 P2
  S400
  G4 P2
  S600
  G4 P2
  ```
