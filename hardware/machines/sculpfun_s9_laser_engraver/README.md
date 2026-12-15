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

Pending for machine firmware — export any custom firmware/settings from the controller.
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
- TODO: write the board down here and save the output of `$$`.
