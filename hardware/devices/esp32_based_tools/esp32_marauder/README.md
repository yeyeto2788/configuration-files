# ESP32 Marauder

**Description:** [ESP32 Marauder](https://github.com/justcallmekoko/ESP32Marauder) firmware for the
CYD board: a Wi-Fi and Bluetooth analysis and testing suite.

## Source / Version

- Type: device
- Firmware/App version: 1.9.0, build for the ESP32-2432S028 2-USB board
- Last updated: 2026-12-16

## Files

| File | Description |
| ---- | ----------- |
| `esp32_marauder_v1_9_0_cyd_2432S028_2usb.bin` | Marauder 1.9.0 application image for this board. |

## Backup

Upstream release file, not read back from the board.

## Restore

Flash with the [Marauder web flasher](https://justcallmekoko.github.io/ESP32Marauder/) or
`esptool.py`. This file is the application image; the flasher also writes the bootloader and
partition table and sets the offsets. Marauder writes its own captures to the microSD.

## Notes

- Marauder, Bruce and GhostESP cannot all be on the board at once: flashing one replaces the
  previous firmware. The launcher in [`../bruce`](../bruce/README.md) can load whichever app `.bin`
  files are on the microSD instead.
