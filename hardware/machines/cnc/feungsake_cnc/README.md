# Feungsake CNC

**Description:** Configuration and firmware backups for the Feungsake CNC machine.

## Source / Version

- Type: machine (CNC)
- Firmware/App version: unknown (TBD, see [`t8_cnc`](../t8_cnc/README.md) for the Grbl
  settings format this likely follows)
- Last updated: 2026-12-16

## Files

_No backup files added yet. Based on [`t8_cnc`](../t8_cnc/README.md), expect something
like:_

| File | Description |
| ---- | ----------- |
| `hex_files/` | Grbl (or other) firmware `.hex`. |
| Grbl `$$`/`$#`/`$G`/`$I`/`$N` dump | Controller settings, recorded in this README. |

## Backup

Pending — dump Grbl settings over serial (`$$`, `$#`, `$G`, `$I`, `$N`) and save the
firmware `.hex` if a custom build is flashed.

## Restore

Pending.

## Notes

- Placeholder folder; fill in once the machine's config has been backed up.
- Known so far: 1000x1000x130mm work area, 500W ER11 spindle, NEMA17 motors on lead screws. The
  cut profiles in [`Kirimoto`](../../../../software/Kirimoto/README.md) assume these values and
  still need the `$$` dump to be checked against the real limits.
