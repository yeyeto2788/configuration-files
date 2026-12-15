# Sculpfun S9 Laser Engraver

**Description:** Configuration backups for the Sculpfun S9 laser engraver, controlled
via LightBurn (see [`LightBurn`](LightBurn/README.md)).

## Source / Version

- Type: machine (laser engraver)
- Firmware/App version: not read from the machine. Files here: Grbl 1.1h (build 20220407) and
  MKS DLC32 V2.08
- Last updated: 2026-12-16

## Files

| Folder | Description |
| ------ | ----------- |
| [`LightBurn`](LightBurn/README.md) | LightBurn preferences (device/cut settings) for this machine. |
| `User_Manual_of_SCULPFUN_S6_S9.pdf` | Vendor user manual (covers both S6 and S9 models). |
| `8-bit-Firmware.hex` | Grbl 1.1h, build 20220407, for an 8-bit (AVR) controller board. |
| `DLC32Normal version.bin` | Full 4 MB flash image for the MKS DLC32 V2.0 (ESP32) board, Grbl_ESP32 version `V2.08(8M.H35.20220509)`. Its settings area is empty: no Wi-Fi data inside. |

## Backup

**Missing: the controller settings have never been exported.** With the laser connected, in the
LightBurn console (or any serial terminal at 115200 baud):

1. `$I`: firmware version and build options. It also tells which board this is.
2. `$$`: all the settings.
3. `$#`: the stored offsets (G54 and the others). They are not part of `$$`.
4. `$N`: the startup lines, also not part of `$$`.

Save the four answers together here as `grbl_settings_<YYYYMMDD>.txt`.

See [`LightBurn`](LightBurn/README.md) for the software-side backup.

## Restore

Machine firmware (not tested from this repository). Check which board is in the machine first:
the two files are for different controllers.

- 8-bit board: flash the `.hex` with `avrdude` or any Grbl uploader.
- MKS DLC32: the `.bin` is a whole-flash image, so it is written at address 0 and erases the
  stored settings: `esptool.py --chip esp32 write_flash 0x0 "DLC32Normal version.bin"`.

For LightBurn device/cut settings, see
[`LightBurn`](LightBurn/README.md).

## Notes

- The board in this machine is not known. To find out, connect over USB, send `$I` in the
  LightBurn console and read the version, or look at the board: the MKS DLC32 has its name
  printed on it and an ESP32 module. Do not flash either file before that.
- TODO: write the board down here and save the output of `$I`, `$$`, `$#` and `$N` (see Backup).
- Confirmed by the owner (2026-12-16): the machine has limit switches, and it homes to the bottom
  right when LightBurn opens the port. So homing is enabled in the controller (`$22=1`), unlike
  the defaults of `8-bit-Firmware.hex`.
- The LightBurn backup of 2022 had homing on connection turned off. It was turned on here on
  2026-12-16 (`HomeOnStartup: true`) to match. It is not known whether LightBurn or the controller
  starts that homing today.

### Starting jobs from the homing corner

To use the bottom right corner, where the laser homes, as the 0,0 of every job, no firmware
change is needed. In LightBurn:

1. Connect, and let the laser finish homing.
2. In the Move window, press `Set Origin`.
3. In the Laser window, choose `Start From: User Origin` and mark the bottom right dot in
   `Job Origin`. The job then goes to the left and up from that corner.
4. In the Move window, press `Set Finish Position` with the head still there. Otherwise the head
   may go to 0,0, the top right corner, after each job.
5. Press `Frame` before the first job, to check that it stays inside the bed.

Home at every power-on before starting a job. LightBurn keeps the origin in its preferences: the
backup here already has the origin and the finish position, so after restoring it only step 3 and
the `Frame` check are left. In LightBurn 1.6 or later, also enable `CNC Machine` in the device
settings, for machines with negative coordinates.

Avoid:

- A G54 offset (`G10 ...`) to move the 0,0. LightBurn asks for G54 at 0,0 and warns that
  `User Origin` may fail with an offset. Check it with `$#`.
- Changing `$3` or `$23` to force a 0,0 at the bottom right. It reverses the X axis, and any
  program not set up for it engraves mirrored.

Not tested on the machine yet. Source: the LightBurn
[GRBL configuration](https://docs.lightburnsoftware.com/2.1/Guides/GRBLConfiguration/) and
[job origin](https://docs.lightburnsoftware.com/2.1/Reference/CoordinatesOrigin/) guides.

### Where the limit switch setup comes from

The switches were added by the owner following these videos by Dragoncut (German):

- [Part 1: mounting the switches](https://www.youtube.com/watch?v=ran-rUKmnGM)
- [Part 2: Grbl and LightBurn settings](https://www.youtube.com/watch?v=i5AppWIcuKs)

Another S9 owner who followed the same videos
[posted the resulting settings](https://forum.lightburnsoftware.com/t/help-asked-concerning-limit-switches-on-sculpfun-s9/66145):
`$21=1`, `$22=1`, `$23=2` (bottom right), `$27=3`, `$130=410`, `$131=400`. With them, standard
Grbl ends the homing at X = 0 - 3 = -3 and Y = -400 + 3 = -397, the same numbers stored in the
2022 LightBurn backup. So `-3, -397` is very likely right, but these are the settings of another
machine, and the video itself was not transcribed: confirm with `?` and `$$` as described below.

### Where each job starts and ends

**Check this first:** `-3, -397` is only right if the controller reports those numbers after homing.
Send `?` in the console once homing ends:

- `MPos:-3.000,-397.000`: the values are right.
- `MPos:0.000,0.000`: this firmware sets its zero at the homing corner. Then the origin and the
  finish position must be `0, 0`. With `-3, -397` the head would try to go 397mm below the corner
  and hit the frame.

In both cases, pressing `Set Origin` and `Set Finish Position` right after homing stores the right
numbers. Do it before `Frame` or any job.

The backup has one device, and these settings apply to all its jobs:

| Moment | Setting | Value | Corner |
| ------ | ------- | ----- | ------ |
| On connection | `HomeOnStartup` | true | bottom right |
| Job origin | `UserOriginX/Y` | -3, -397 | bottom right |
| End of the job | `UserFinishX/Y` | -3, -397 | bottom right |
| Extra G-code | `StartGCode`, `EndGCode` | empty | no extra moves |

The origin is the corner of the design, not the first point burned: the head goes from there to
the first line. `Start From` and `Job Origin` are not covered by this table: check them before
each job, and after opening a project, which can bring its own.

To check a real job without burning, draw a 50mm square at the start settings above and use
`Save GCode` in LightBurn. Expected, if the file uses absolute coordinates (`G90`): the cut stays
between X-53 and X-3 and between Y-397 and Y-347, and the last move goes to X-3 Y-397.

### Check it, and what to edit

The same corner has two names, depending on who counts. Expected values, still to be confirmed:

| Corner | For the machine (Grbl) | Counting from the job origin |
| ------ | ---------------------- | ---------------------------- |
| Bottom right, after homing: jobs start and end here | X-3 Y-397 | 0, 0 |
| Top right | X-3 Y-3 | 0, 394 |

LightBurn stores the origin and the finish position in machine values, so `-3, -397` in its
preferences means "the homing corner". To finish at the top right instead, set the finish position
to `-3, -3`. Do not use `0, 0`: that is where the right limit switch triggers.

Save the output of `$I`, `$$`, `$#` and `$N` before changing anything (see Backup). Then, in the
LightBurn console, with the laser off and a hand near the power switch:

1. Send `$H`. The head must go to the bottom right corner.
2. Send `?`. The answer must have `MPos:-3.000,-397.000`. If it shows `WPos`, send `$10=1` and
   repeat.
3. Send `$#`. `G54` must be `0.000,0.000,0.000`.
4. In the Move window, jog 10mm left and 10mm up. The head must move that way, and `?` must give
   X-13 Y-387.
5. Choose `User Origin` and the bottom right `Job Origin`, draw a 50mm square and press `Frame`.
   The head must trace it to the left and up from the homing corner.

| If this happens | Edit |
| --------------- | ---- |
| `$H` answers `error:5` | Homing was disabled, for example by a settings reset: `$22=1`. |
| It homes to another corner | `$23`: 0 top right, 1 top left, 2 bottom right, 3 bottom left. |
| `?` gives other numbers in the right corner | Nothing in Grbl. Press `Set Origin` and `Set Finish Position` there, or write those numbers in `UserOriginX/Y` and `UserFinishX/Y` of the `.lbprefs`. |
| `G54` is not zero | `G10 L2 P1 X0 Y0`, then home and press `Set Origin` again. |
| An axis jogs the wrong way | `$3`: add 1 to invert X, 2 to invert Y (or subtract it if it was already added). Then check the homing corner again. |
| The square goes out of the bed | `Job Origin` is not the bottom right dot, or `Start From` is not `User Origin`. |
| The head ends in another corner | `Set Finish Position`. |

Change one thing at a time and start again from step 1. Write the final `$$` in this folder.

### Homing corner and 0,0

Homing at the bottom right while machine 0,0 is at the top right is not an error by itself. By
default Grbl puts machine 0,0 at the maximum of X and Y whatever corner it homes to, so the whole
bed has negative coordinates. After homing at the bottom right of a 400x400 bed with a 3mm
pull-off, the position is X-3 Y-397.

The LightBurn backup has exactly those values as its user origin (`UserOriginX` -3, `UserOriginY`
-397), which supports that layout. It is a deduction from the 2022 backup, not a reading of the
machine. To confirm it, compare the `$$` output with this:

| Setting | Expected | Default in `8-bit-Firmware.hex` |
| ------- | -------- | ------------------------------- |
| `$22` homing enabled | 1 | 0 |
| `$23` homing direction | 2 (X to maximum, Y to minimum) | 3 (both to minimum: bottom left) |
| `$27` pull-off, mm | 3 | 3 |
| `$130` X travel, mm | any: not used when homing to the maximum | 410 |
| `$131` Y travel, mm | 400 | 400 |

If the expected values are confirmed, two of them differ from the `.hex` defaults: resetting the
settings (`$RST=$`), or a flash that clears them, would lose the homing setup. Export them first.
