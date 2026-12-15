# Baofeng BF-88E

**Description:** Channel backup of a Baofeng BF-88E handheld radio (PMR446), with the
vendor software and manual needed to write it back.

## Source / Version

- Type: device
- Firmware/App version: radio firmware unknown; read with CHIRP `next-20251205` as model
  Baofeng BF-888
- Last updated: 2025-12-06

## Files

| File | Description |
| ---- | ----------- |
| `Baofeng_BF-888_20251206.img` | Full CHIRP image of the radio memory. This is the file to restore. |
| `Baofeng_BF-888_20251206.csv` | The same 16 channels as CSV, to read or edit without a radio. |
| `Programming Software & Chirp BF-88A & 88E.zip` | Vendor programming software and an old CHIRP (2018-05-19), Windows only. |
| `BF-88A&E User Manual [EN+DE].pdf` | User manual. |

## Backup

With the radio off, plug in the programming cable, turn the radio on and, in
[CHIRP](https://chirpmyradio.com):

1. `Radio > Download From Radio`, vendor Baofeng, model BF-888.
2. `File > Save As` for the `.img`, and `File > Export to CSV` for the `.csv`.

Name both files `Baofeng_BF-888_<YYYYMMDD>`.

## Restore

1. Open the `.img` in CHIRP.
2. Connect the radio as above and use `Radio > Upload To Radio`.

## Notes

- Channels 1-16 are the 16 PMR446 channels (446.00625 to 446.19375 MHz, 12.5 kHz apart),
  narrow FM, with no CTCSS/DCS tone.
- The CSV lists 1.0 W on every channel. Licence-free PMR446 in Europe is limited to 0.5 W
  ERP: check the power level before transmitting.
- The vendor software has not been tested with this backup.
