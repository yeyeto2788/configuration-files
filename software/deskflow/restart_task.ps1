<#
.SYNOPSIS
    Creates (or removes) the scheduled task that lets a normal user restart the
    Deskflow service without a UAC prompt. Used by the Macro Deck "Restart Deskflow"
    button (see ../macro_deck/README.md).

.DESCRIPTION
    Deskflow runs as the Windows service "Deskflow" (deskflow-daemon.exe). Restarting a
    service needs administrator rights, so a button that calls Restart-Service directly
    triggers UAC every time, and keys cannot be sent to the UAC prompt (secure desktop).
    A scheduled task created once with "highest privileges" can then be started by the
    same user without elevation:  schtasks /Run /TN "MacroDeck\RestartDeskflow"

    The script re-launches itself elevated when needed (one UAC prompt, once).

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File restart_task.ps1          # create / update
    powershell -ExecutionPolicy Bypass -File restart_task.ps1 -Remove  # delete
    powershell -ExecutionPolicy Bypass -File restart_task.ps1 -Test    # run it once
#>
param([switch]$Remove, [switch]$Test)

$TaskName = 'MacroDeck\RestartDeskflow'
$Action = 'powershell -NoProfile -WindowStyle Hidden -Command Restart-Service -Name Deskflow -Force'

if ($Test) {
    schtasks /Run /TN $TaskName
    exit $LASTEXITCODE
}

$admin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $admin) {
    $argList = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', "`"$PSCommandPath`"")
    if ($Remove) { $argList += '-Remove' }
    Start-Process powershell -Verb RunAs -Wait -ArgumentList $argList
    exit
}

if ($Remove) {
    schtasks /Delete /TN $TaskName /F
} else {
    # A one-off trigger far in the future: the task only runs when started on demand.
    # It belongs to the user who creates it, who can then start it with /Run unelevated.
    schtasks /Create /TN $TaskName /TR $Action /SC ONCE /SD 01/01/2030 /ST 00:00 /RL HIGHEST /F
}
if ($LASTEXITCODE -ne 0) { Read-Host 'Failed, press Enter to close' }
