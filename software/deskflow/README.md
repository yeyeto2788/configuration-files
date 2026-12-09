# Deskflow

**Description:** [Deskflow](https://github.com/deskflow/deskflow) (keyboard/mouse sharing) on
Windows: the scheduled task that lets the Macro Deck "Restart Deskflow" button restart the
service without a UAC prompt.

## Source / Version

- Type: software
- Firmware/App version: Deskflow 1.27.0 (Windows service `Deskflow`, `C:\Program Files\Deskflow\deskflow-daemon.exe`)
- Last updated: 2026-12-09

## Files

| File | Description |
| ---- | ----------- |
| `restart_task.ps1` | Creates, removes or test-runs the scheduled task `MacroDeck\RestartDeskflow`. |

## Backup

N/A: there is no Deskflow configuration here yet, only the task, and the script re-creates
it. To check that the task exists and what it runs:

```powershell
schtasks /Query /TN "MacroDeck\RestartDeskflow" /V /FO LIST
```

## Restore

Set this up on a new Windows install, after installing Deskflow (as a service) and Macro Deck.

1. Create the task. Run the script from any PowerShell; it asks for elevation once (one
   UAC prompt):

   ```powershell
   powershell -ExecutionPolicy Bypass -File software\deskflow\restart_task.ps1
   ```

   It does the same as running this from a PowerShell opened as administrator:

   ```powershell
   schtasks /Create /TN "MacroDeck\RestartDeskflow" /TR "powershell -NoProfile -WindowStyle Hidden -Command Restart-Service -Name Deskflow -Force" /SC ONCE /SD 01/01/2030 /ST 00:00 /RL HIGHEST /F
   ```

2. Check it from a normal, non-elevated PowerShell. It should print `SUCCESS` with no UAC
   prompt, and Deskflow reconnects a few seconds later:

   ```powershell
   powershell -ExecutionPolicy Bypass -File software\deskflow\restart_task.ps1 -Test
   ```

3. Nothing to change in Macro Deck. The button (Utilities folder) runs
   `schtasks /Run /TN "MacroDeck\RestartDeskflow"`. Only if the task is missing does it fall
   back to `Start-Process -Verb RunAs`, which shows the UAC prompt.

To remove the task: `restart_task.ps1 -Remove`.

## Notes

- Why a task: restarting a service needs administrator rights. A button that calls
  `Restart-Service` directly gets a UAC prompt every time. Windows shows that prompt on the
  secure desktop, so Macro Deck cannot press its keys. A task created once with
  `/RL HIGHEST` runs elevated, and the user who created it can start it without elevation.
- The task belongs to the account that creates it. Create it while logged in as the same
  user that runs Macro Deck.
- The trigger (once, 2030-01-01) is a placeholder: `schtasks` needs a trigger, and the task
  only runs when started on demand. `/SD` follows the system date format, and 01/01 reads
  the same in both orders.
- macOS and Linux do not need this. There the button kills and restarts the Deskflow
  process directly (see `../macro_deck/README.md`).
