# Bruce

**Description:** [Bruce](https://github.com/pr3y/Bruce) firmware for the CYD board, its loader,
and the config files that hold the UI, pin and launcher settings.

## Source / Version

- Type: device
- Firmware/App version: Bruce for CYD 2-USB; launcher build included. Exact Bruce version not
  recorded: check `About` on the device.
- Last updated: 2026-12-16

## Files

| File | Description |
| ---- | ----------- |
| `Bruce-CYD-2USB.bin` | Bruce firmware for the ESP32-2432S028 2-USB board. |
| `Bruce-LAUNCHER_CYD-2USB.bin` | The loader that boots other `.bin` apps from the microSD. |
| `bruce.conf` | Bruce settings: theme/colours, sound, startup, QR codes, evil-portal endpoints. |
| `brucePins.conf` | Per-device pin map (IR, RF/CC1101, NRF24, SD, I2C, UART, GPS), keyed by the board MAC. |
| `config.conf` | Launcher settings (Web UI user, download path, colours, Wi-Fi). Redacted, see Notes. |

## Backup

These live in the microSD root (`bruce.conf`, `brucePins.conf`) and are read by Bruce. `config.conf`
is the launcher's. Copy them from the card. The `.bin` files are upstream releases, not read back
from the board.

## Restore

1. Flash `Bruce-CYD-2USB.bin` with the [Bruce web flasher](https://bruce.computer) or `esptool.py`;
   the web flasher sets the right offsets for the board.
2. For the launcher workflow, flash `Bruce-LAUNCHER_CYD-2USB.bin` instead, and keep the app `.bin`
   files on the microSD for it to load.
3. Copy the three `.conf` files to the microSD root.

## Notes

- `config.conf` had a real saved Wi-Fi network and a Web UI password. Both passwords and the Wi-Fi
  name were replaced with `CHANGEME` before committing, because this repository is public. Set the
  real values on the device; they are not needed in the backup.
- `bruce.conf` keeps Bruce's default Web UI login (`admin` / `bruce`) and default access point
  (`BruceNet` / `brucenet`). Change them on the device if it is used anywhere untrusted.
- `brucePins.conf` is keyed by the board MAC `5C:01:3B:8A:38:E0`. On another board the key would
  not match and Bruce would fall back to defaults.
