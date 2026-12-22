# Sculpfun S9 - Current Configuration
# Location: hardware/machines/sculpfun_s9_laser_engraver/
# Created: 2026-12-22
# Based on captured data: sculpfun.txt, sculpfun_more_info.txt

---

## Machine Identification

**Type:** Sculpfun S9 laser engraver  
**Controller Board:** MKS DLC32 V2.0  
**Firmware (from $I):** `1.1h.20190825` (Grbl 1.1h, build 2019-08-25)  
**Firmware (in .bin):** `V2.08(8M.H35.20220509)` (optional, for flashing)  
**Last Updated:** 2026-12-22  

---

## Captured GRBL Settings (`$$`) - From sculpfun.txt

| Setting | Value | Description |
| ------- | ----- | ----------- |
| `$21` | 1 | Limit switches enabled |
| `$22` | 1 | Homing enabled |
| `$23` | 2 | Homing direction: bottom right |
| `$27` | 3.000 | Pull-off, mm |
| `$130` | 410 | X travel, mm |
| `$131` | 400 | Y travel, mm |
| `$100`-`$102` | 80.000, 80.000, 250.000 | Step/mm |
| `$110`-`$112` | 6000.000, 6000.000, 1000.000 | Max velocity |

✅ **Firmware actual:** `1.1h.20190825` (capturado por `$I` en la máquina)

---

## Captured GRBL Offsets (`$#`) - From sculpfun_more_info.txt

| Command | Value | Description |
| ------- | ----- | ----------- |
| `$I` | [VER:1.1h.20190825:] | Firmware version |
| `[OPT:V,15,128]` | Options: Var-speed, auto-bidirectional, 128 steps |
| `$#` | [G54:0.000,0.000,0.000] | G54 work coordinate offset |

✅ **Confirmado:** G54 offset es `0.000,0.000,0.000`

---

## LightBurn Preferences - 20221007.lbprefs (EDITADO HOY)

### Configuración ACTUAL (antes de este cambio):

| Setting | Valor |
| -------- | ------ |
| `HomeOnStartup` | `true` |
| `UserOriginX` | `-3` |
| `UserOriginY` | `-397` |
| `UserFinishX` | `-3` |
| `UserFinishY` | `-397` |

### CONFIGURACIÓN MODIFICADA HOY (para que trabajos empiecen/termina en `0,0`):

| Setting | **Nuevo Valor** | Descripción |
| -------- | --------------- | ----------- |
| `UserOriginX` | **`0`** | Origen del trabajo en `0,0` |
| `UserOriginY` | **`0`** | Origen del trabajo en `0,0` |
| `UserFinishX` | **`0`** | Cabeza regresa a `0,0` después del trabajo |
| `UserFinishY` | **`0`** | Cabeza regresa a `0,0` después del trabajo |
| `HomeOnStartup` | `true` | Home on connect (mantener) |

### Qué cambia con esto:

- **Anterior:** After homing, UserOrigin was at `-3, -397` (offset from machine corner)
- **Actual:** After homing, UserOrigin is at `0,0` (exactly at the homing corner position)
- **Misma lógica:** After homing goes to bottom-right corner, pero `0,0` ahora está allí

---

## Estructura de Archivos en Este Directorio

| Archivo | Descripción |
| -------- | ----------- |
| `README.md` | Documentación general de la máquina |
| `LightBurn/20221007.lbprefs` | Preferencias LightBurn (fue editado hoy) |
| `8-bit-Firmware.hex` | Firmware para controladores 8-bit AVR |
| `DLC32Normal version.bin` | Flash image para MKS DLC32 V2.0 (ESP32) |
| `User_Manual_of_SCULPFUN_S6_S9.pdf` | Manual del usuario |
| `sculpfun_s9_configuration_current.md` | **Este archivo** — resumen de configuración actual |
| `.gitignore` | Archivos a ignorar en git |

---

## Pasos Aplicados Hoy

1. ✅ Leí los archivos crudos: `sculpfun.txt`, `sculpfun_more_info.txt`
2. ✅ Confirmé firmware actual: `1.1h.20190825` (no V2.08)
3. ✅ Modifiqué `20221007.lbprefs`: Cambié `UserOrigin/X/Y` y `UserFinish/X/Y` de `-3, -397` a `0,0`
4. ✅ Creé este archivo de resumen con datos correctos

---

## Próximo Paso Recomendado

Reinicia LightBurn después de este cambio y verifica:
1. Conecta la máquina por USB
2. Ejecuta `$H` — head va a esquina inferior derecha
3. Verifica `?` muestra posición
4. Inicia un trabajo pequeño — debería empezar y terminar en `0,0`

*Configuración actualizada 2026-12-22 basándose estrictamente en los archivos capturados.*