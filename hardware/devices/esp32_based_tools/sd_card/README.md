# microSD Card

**Description:** The content of the microSD used with the ESP32 tools: scripts, IR codes, captive
portals and the folders the firmware reads from and writes to.

## Source / Version

- Type: device
- Firmware/App version: shared across Bruce, ESP32 Marauder and GhostESP
- Last updated: 2026-12-16

## Files

| Folder | Description |
| ------ | ----------- |
| `scripts/interpreter` | Bruce interpreter scripts (`.js`): games, calculators, IR/RF/Wi-Fi brute tools, GIF players. |
| `scripts/infrared` | IR code files (`.ir`) for TVs, ACs, consoles and universal remotes. |
| `scripts/portals`, `scripts/wifi` | Captive-portal (evil portal) HTML pages, English and pt-br. |
| `scripts/nfc` | Demo RFID dumps (`bruce_repo.rfid`, `rickroll.rfid`). |
| `scripts/rf`, `scripts/pwnagotchi`, `scripts/reverseshell`, `scripts/themes` | RF brute script, pwnagotchi spam list, BruceC2 reverse-shell notes, theme builder. |
| `scripts/BadUSB and BlueDucky` | DuckyScript editor pages and a BadUSB payload list. |
| `scripts/GhostESP` | GhostESP companion material: the desktop control app (Python/Qt), the web UI source and a screen-mirror helper. |
| `ghostesp/` | The folders GhostESP reads from and writes to on the card (`pcaps`, `scans`, `gps`, `nfc`, `infrared`, `evil_portal/portals`, ...). Kept empty here; see Notes. |

## Backup

Copy the card's contents here, keeping the layout. Leave out the captured data (see Notes): the
`.gitignore` already stops it from being committed.

## Restore

Copy `scripts/` and the `ghostesp/` folder tree back to the root of a FAT32 microSD, then insert it
in the board. The empty `ghostesp/` folders only need to exist; the firmware fills them.

## Notes

- The `ghostesp/` folders are kept empty on purpose, with a `.gitkeep` file each so the layout
  survives in git. Their real contents (packet captures, scan and GPS logs, card dumps) can hold
  other people's data and must not be committed to this public repository.
- The scripts come from the Bruce and GhostESP projects and their communities; they are kept as
  downloaded, not written here.
