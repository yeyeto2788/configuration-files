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

Save the three answers together here as `grbl_settings_<YYYYMMDD>.txt`.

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
- TODO: write the board down here and save the output of `$I`, `$$` and `$#` (see Backup).

### Starting jobs from the homing corner

To use the bottom right corner, where the laser homes, as the 0,0 of every job, no firmware
change is needed. In LightBurn:

1. Home the laser.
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
