# gaiaswindow installer — elevated PowerShell
$Dir = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
New-Item -ItemType Directory -Force "$Dir\data" | Out-Null
$py = (Get-Command python -ErrorAction SilentlyContinue).Source
if (-not $py) { $py = (Get-Command py).Source }
$action = New-ScheduledTaskAction -Execute $py -Argument "`"$Dir\core\agent.py`"" -WorkingDirectory $Dir
$trigger = New-ScheduledTaskTrigger -AtLogOn
$settings = New-ScheduledTaskSettingsSet -RestartCount 999 -RestartInterval (New-TimeSpan -Minutes 1) -ExecutionTimeLimit (New-TimeSpan -Hours 0)
$env:NEXUS_DEVICE = "gaiaswindow"
Register-ScheduledTask -TaskName "NexusProactiveWare" -Action $action -Trigger $trigger -Settings $settings -Force | Out-Null
Start-ScheduledTask -TaskName "NexusProactiveWare"
Write-Host "gaiaswindow agent persistent via Scheduled Task NexusProactiveWare (auto-restart)"
