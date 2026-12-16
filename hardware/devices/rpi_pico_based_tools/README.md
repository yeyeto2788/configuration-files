# Raspberry Pi Pico Based Tools

**Description:** Firmware and software that turn a Raspberry Pi Pico (RP2040 / RP2350)
board into a bench tool. Kept here to be able to flash a board without downloads.

## Source / Version

- Type: device
- Firmware/App version: blueTag 2.1.2; the others in their own folders
- Last updated: 2026-12-16

## Files

| File / folder | Description |
| ------------- | ----------- |
| `blueTag-v2.1.2.uf2` | [blueTag](https://github.com/Aodrulez/blueTag): hardware hacking multi-tool for RP2040 boards (finds debug interface pins). |
| [`pico_ducky`](pico_ducky/README.md) | USB keystroke injection (USB Rubber Ducky clone). |
| [`rpi_pico_logic_analyzer`](rpi_pico_logic_analyzer/README.md) | Logic analyzer firmware and PC software. |

## Backup

N/A: these are upstream release files, not read from a board. When updating one, replace
the file and the version in this README.

## Restore

Flash a `.uf2` file (the same for every tool):

1. Hold the BOOTSEL button while plugging the board into USB. It shows up as a drive
   (`RPI-RP2` on a Pico).
2. Copy the `.uf2` to that drive. The board reboots into the new firmware.

## Notes

- A board holds one of these firmwares at a time.
