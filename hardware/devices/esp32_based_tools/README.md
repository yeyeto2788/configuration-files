# ESP32 Based Tools

**Description:** Firmware and SD-card content for a CYD (Cheap Yellow Display) ESP32 board
used as a wireless/IR/RF multi-tool. Kept here to reflash and set up the board after a wipe.

## Source / Version

- Type: device
- Firmware/App version: Bruce, ESP32 Marauder 1.9.0, GhostESP 1.8.1 and 1.9.1 (see each subfolder)
- Last updated: 2026-12-16

## Hardware

The board is an ESP32-2432S028R "Cheap Yellow Display": 2.8 inch 320x240 ILI9341 screen with
resistive touch, and two USB ports (USB-C and micro-USB), the "2USB" / `2432S028_2usb` variant.
All the firmware here is built for that exact board; a different CYD revision needs a different
build. The device MAC is `5C:01:3B:8A:38:E0`, which Bruce and the launcher use as the key for the
per-device settings.

## Files

| Folder | Description |
| ------ | ----------- |
| [`bruce`](bruce/README.md) | [Bruce](https://github.com/pr3y/Bruce) firmware, its launcher and their config files. |
| [`esp32_marauder`](esp32_marauder/README.md) | [ESP32 Marauder](https://github.com/justcallmekoko/ESP32Marauder) 1.9.0 firmware. |
| [`ghost_esp`](ghost_esp/README.md) | [GhostESP](https://github.com/jaylikesbunda/Ghost_ESP) firmware, versions 1.8.1 and 1.9.1. |
| [`sd_card`](sd_card/README.md) | What lives on the microSD: scripts, IR codes, portals and the folders the tools write to. |
| `.gitignore` | Keeps captured data and real credentials out of this public repository. |

## Backup

One board at a time holds one of these firmwares. To back up a firmware exactly as flashed, read
the whole flash with `esptool.py read_flash 0x0 0x400000 full-4MB.bin`. The config files and the SD
card are copied from the microSD; see each subfolder.

## Restore

Flash the firmware of one tool (see its subfolder), then copy the matching config files and the
`sd_card` content to the microSD.

## Notes

- These are wireless and RF pentest tools. Use them only on networks and devices you own or have
  permission to test.
- This repository is public. Two kinds of files must never be committed with real content:
  captured data (Wi-Fi handshakes, pcaps, scan and GPS logs, card dumps) and saved credentials
  (Wi-Fi passwords, Web UI passwords). The `.gitignore` blocks the first; for the second, the
  config files here were redacted (passwords set to `CHANGEME`) before committing.
