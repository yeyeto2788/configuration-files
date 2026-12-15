# Pico Ducky

**Description:** [pico-ducky](https://github.com/dbisu/pico-ducky), which turns a Pico into
a USB keyboard that types a DuckyScript payload. Use it only on computers you own or are
allowed to test.

## Source / Version

- Type: device
- Firmware/App version: pico-ducky 3.2, on CircuitPython 9.2.1
- Last updated: 2026-12-16

## Files

| File / folder | Description |
| ------------- | ----------- |
| `pico-ducky-v3.2-WIN_ES/` | Ready to copy to the board, for a Spanish Windows keyboard layout. Same content as the `.zip` below. |
| `pico-ducky-v3.2-WIN_ES.zip` | Release for the Spanish layout. |
| `pico-ducky-v3.2-US.zip` | Release for the US layout. |
| `pico-ducky-3.2_source_code.zip` | Source code of that release. |
| `rick_roll.dd` | Example payload (opens a video through `cmd.exe`). |
| `duckyscript_cheatsheet.pdf` | DuckyScript reference. |

## Backup

N/A: upstream release files. Payloads of your own are the only thing to back up: copy the
`payload*.dd` files from the `CIRCUITPY` drive.

## Restore

Full steps in `pico-ducky-v3.2-WIN_ES/INSTALL.txt`. In short:

1. Flash the CircuitPython `.uf2` of the exact board (Pico, Pico W, Pico 2 or Pico 2 W) from
   `pico-ducky-v3.2-WIN_ES/`. The board comes back as a `CIRCUITPY` drive.
2. Copy the `lib` folder and every `*.py` file to the root of `CIRCUITPY`.
3. Connect GP0 to GND (setup mode: the payload does not run).
4. Copy the payload to the root of `CIRCUITPY` as `payload.dd`.
5. Unplug the board and remove the jumper. The payload runs the next time it is plugged in.

## Notes

- The keyboard layout must match the target computer, or the typed symbols come out wrong.
- GP4, GP5, GP10 and GP11 to GND select `payload.dd`, `payload2.dd`, `payload3.dd` and
  `payload4.dd`.
- GP15 to GND changes whether the USB drive is visible; the default depends on the board (see
  `boot.py`).
- `secrets.py` holds the access point name and password used by the Wi-Fi boards. The one here
  has the upstream example values. Change them on the board, and do not commit real ones: this
  repository is public.
