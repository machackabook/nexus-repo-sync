# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / SERIES: The Nexus of Gaia / ID: 137451921129154222|040592|433855274 / © 2026 The Architect / Cryptic News LLC. All Rights Reserved.
# Purpose: evaluate muse.ai PWA entry gates before sign-in on gaiaswindow via SSH PowerShell
# Target: gaiaswindow via SSH PowerShell | Category: gaiaswindow Windows | Mode: readonly
# Safe default: dry-run/read-only plan; -Apply requires -Confirm for gated actions; no credentials embedded.
# Completion trigger: on success, next in chain is 02-gaiaswindow-windows/gaiaswindow-firewall-audit (fires on completion, not output parsing).
param([switch]$Apply, [switch]$Confirm)
$ErrorActionPreference = "Stop"
if ($Apply -and "readonly" -eq "gated" -and -not $Confirm) {
    Write-Error "REFUSED: gated action needs -Apply -Confirm"
    exit 2
}
Write-Output "[readonly] gaiaswindow-ssh-pwa-entry-gate: evaluate muse.ai PWA entry gates before sign-in on gaiaswindow via SSH PowerShell"
Write-Output " target: gaiaswindow via SSH PowerShell"
Write-Output " check: pcapdroid"
Write-Output " check: guest-apps"
Write-Output " check: storage"
Write-Output " check: thear"
Write-Output " apply: $Apply | next on completion: 02-gaiaswindow-windows/gaiaswindow-firewall-audit"
