# Raspberry Pi Pico Logic Analyzer

**Description:** [LogicAnalyzer](https://github.com/gusmanb/logicanalyzer) firmware for
Pico boards and the PC application that captures and decodes the signals.

## Source / Version

- Type: device
- Firmware/App version: firmware 6.0.0, PC software 6.0.0.1
- Last updated: 2026-12-16

## Files

| File / folder | Description |
| ------------- | ----------- |
| `logic-analyzer-firmware_v6.0.0_BOARD_<board>.zip` | Firmware for `PICO`, `PICO_2` and `ZERO` boards. |
| `logic-analyzer-firmware_v6.0.0_BOARD_<board>_Turbo.zip` | The "Turbo" build for the same boards. |
| `all-in-one_6.0.0.1-win-x64.zip` | PC software for Windows. |
| `all-in-one_6.0.0.1-linux-x64.zip` | PC software for Linux. |
| `all-in-one_6.0.0.1-osx-arm64.zip` | PC software for macOS (Apple silicon). |
| `all-in-one_6.0.0.1-win-x64/` | The Windows `.zip`, extracted (same content). |

## Backup

N/A: upstream release files.

## Restore

1. Unzip the firmware that matches the board and flash it as described in
   [the parent README](../README.md#restore).
2. Run the PC software: the extracted folder on Windows, or the `.zip` of the other systems.

## Notes

- The firmware and the PC software belong to the same 6.0 release: update both together.
- The extracted Windows folder repeats what is in its `.zip` (about 1700 files). It can be
  deleted from the repository without losing anything.
