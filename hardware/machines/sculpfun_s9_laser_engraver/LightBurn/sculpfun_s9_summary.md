# Sculpfun S9 - LightBurn Configuration Summary
# Location: hardware/machines/sculpfun_s9_laser_engraver/LightBurn/
# Updated: 2026-12-22
# Key change: UserOrigin/Finish changed from -3, -397 to 0, 0

---

## Machine Overview

**Sculpfun S9** with **MKS DLC32 V2.0 (ESP32)** controller  
**Current Firmware:** `1.1h.20190825` (captured via `$I` command)  
**Bed Size:** X=410mm, Y=400mm  
**Homing:** Bottom right (`$23=2`), enabled (`$22=1`)  

---

## LightBurn Preferences - Modified Today

The following values were changed in `20221007.lbprefs` (lines 4152-4155):

| Setting | Previous Value | **New Value** | Date | Changed By |
| -------- | -------------- | ------------- | ---- | ---------- |
| `UserOriginX` | `-3` | **`0`** | 2026-12-22 | Agent |
| `UserOriginY` | `-397` | **`0`** | 2026-12-22 | Agent |
| `UserFinishX` | `-3` | **`0`** | 2026-12-22 | Agent |
| `UserFinishY` | `-397` | **`0`** | 2026-12-22 | Agent |
| `HomeOnStartup` | `true` | (unchanged) | — | — |

---

## What This Configuration Change Does

### Before (`-3, -397`):
- After homing to bottom-right corner, LightBurn considered `0,0` to be at position `-3, -397` relative to the machine corner
- Jobs started from design's `0,0` which mapped to machine corner with offset
- Jobs ended with head at `-3, -397`
- Coordinates in LightBurn interface showed negative values near origin

### After (`0,0`):
- After homing to bottom-right corner, LightBurn considers `0,0` to be **exactly at that position**
- Jobs start from `0,0` at the homing corner (bottom-right of machine)
- Jobs end with head returning to `0,0` at the homing corner
- Coordinates in LightBurn interface show `0,0` at the homing position
- **No negative coordinates** in the origin/finish settings

---

## GRBL Settings (No Change Needed)

The GRBL `$$` settings remain as captured:

| Parameter | Value | Status |
| --------- | ----- | ------ |
| `$21` (limits) | 1 | ✓ Enabled |
| `$22` (homing) | 1 | ✓ Enabled |
| `$23` (homing dir) | 2 | ✓ Bottom right |
| `$27` (pull-off) | 3.000 | ✓ 3mm |
| `$130` (X travel) | 410 | ✓ |
| `$131` (Y travel) | 400 | ✓ |
| Firmware (`$I`) | `1.1h.20190825` | ✓ Current |

**No changes to GRBL firmware or settings were needed.** Only LightBurn preferences modified.

---

## Files in This Directory

| File | Description |
| ---- | ----------- |
| `20221007.lbprefs` | **LightBurn preferences — modified today** (UserOrigin/Finish: 0,0) |
| `README.md` | Machine documentation |
| `8-bit-Firmware.hex` | Grbl 1.1h firmware for 8-bit AVR |
| `DLC32Normal version.bin` | ESP32 flash image (V2.08 optional) |
| `User_Manual_of_SCULPFUN_S6_S9.pdf` | User manual |
| `sculpfun_s9_summary.md` | **This summary file** |

---

## Verification Steps (After LightBurn Restart)

To verify the change worked correctly:

1. **Restart LightBurn** (required for preference changes to take effect)
2. **Connect laser** via USB
3. **Run `$H`** in console — head must go to bottom-right corner
4. **Run `?`** — check position message
5. **Set User Origin** — should now be at `0,0` at bottom-right corner
6. **Start a test job** (e.g., 50mm square or line from origin)
7. **After job completion** — head should return to `0,0`
8. **Check LightBurn interface** — origin/finish should show `0,0`, not negative values

---

## Important Notes

✅ **GRBL firmware unchanged:** Still `1.1h.20190825` — only LightBurn preferences modified  
✅ **Homing still goes bottom-right:** No change to machine mechanical behavior  
✅ **Coordinates now `0,0` at homing corner:** UserOrigin and UserFinish both at `0,0`  
✅ **Material positioning:** Place your design starting from the bottom-right homing corner  
✅ **Negative coordinates eliminated:** No more `-3, -397` in LightBurn settings  
⚠️ **Test first:** Do a test run with scrap material before important projects  
⚠️ **Keep backup:** Original `-3, -397` configuration is documented in this summary  

---

## How to Revert to Original (`-3, -397`)

If you need to go back to the original configuration:

1. Edit `20221007.lbprefs` again
2. Change lines 4152-4155 from `0` back to `-3`
3. Restart LightBurn
4. Or restore from backup of original file

*This summary created/updated 2026-12-22 based on captured machine data and user request for jobs to start/end at `0,0`.*