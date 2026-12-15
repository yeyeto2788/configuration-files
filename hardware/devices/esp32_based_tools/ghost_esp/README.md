# GhostESP

**Description:** [GhostESP](https://github.com/jaylikesbunda/Ghost_ESP) firmware for the CYD board:
a Wi-Fi, Bluetooth, IR and GPS multi-tool with a web UI.

## Source / Version

- Type: device
- Firmware/App version: 1.8.1 and 1.9.1, builds for the CYD dual-USB board
- Last updated: 2026-12-16

## Files

| File | Description |
| ---- | ----------- |
| `GhostESP_CYDDualUSB_1.9.1.bin` | 1.9.1 application image (same bytes as `firmware.bin` in the 1.9.1 zip). |
| `GhostESP_CYDDualUSB_1.9.1.zip` | 1.9.1 full set: `bootloader.bin`, `partitions.bin`, `firmware.bin`, and `merged.bin`. |
| `GhostESP_CYDDualUSB_1.8.1.zip` | 1.8.1 full set: `bootloader.bin`, `partition-table.bin`, `Ghost_ESP_IDF.bin`. |
| `Ghost_ESP_IDF_1.8.1.bin` | 1.8.1 application image (same bytes as `Ghost_ESP_IDF.bin` in the 1.8.1 zip). |

## Backup

Upstream release files, not read back from the board. 1.9.1 is the newer version; 1.8.1 is kept to
roll back.

## Restore

Easiest is the [GhostESP web flasher](https://flasher.ghostesp.net). With `esptool.py`, for 1.9.1,
either flash the single full image:

```
esptool.py --chip esp32 write_flash 0x0 merged.bin
```

or the three parts from the zip: `bootloader.bin` at `0x1000`, `partitions.bin` at `0x8000`,
`firmware.bin` at `0x10000`. The top-level `.bin` files here are only the application part, so they
go at `0x10000` together with a matching bootloader and partition table.

## Notes

- GhostESP writes its captures and logs to the microSD. Those folders are under
  [`../sd_card`](../sd_card/README.md), kept empty here on purpose (see the `.gitignore`).
