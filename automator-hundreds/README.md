# Automator Hundreds

**384 automator scripts** across 16 categories for the whole environment:
Samsung/Termux, gaiaswindow, MacBook Big Sur, Chromebook/penguin, Fire TV/Roku,
NASMesh, audio hub (Samsung + Fire TV receivers), Nexus Studio, GitHub nexus-repo-sync,
network catalog, security/sanitize gates, backups, media, headless/hub/iPhone,
PXE/Acer/OptiPlex, and Azazel/Gaia/Lilith/Nexus profiles.

## Safety
- Default is dry-run / read-only plan output. Nothing contacts a device by itself.
- `gated` scripts (network-changing or destructive) refuse without `--apply --confirm`
  (PowerShell: `-Apply -Confirm`). No credentials are embedded anywhere.
- Chaining is completion-triggered: each script's metadata names the next script,
  fired on previous-step completion, never on output parsing.

## AZAZEL! fish entry
The `AZAZEL!` command enters the fish environment and indexes this tree:
```fish
function AZAZEL!
    set -l root ~/workspace/automator-hundreds
    python3 $root/scripts/16-profiles-azazel-gaia/azazel-profile-command-tree-index.fish
    # search:  python3 $root/scripts/16-profiles-azazel-gaia/azazel-profile-command-search.fish
    # manifest: $root/MANIFEST.json  (count, categories, paths, purpose, target, trigger)
end
```
Red/black dynamic header: `azazel-profile-header-banner.fish` prints the banner with live counts.

## Regenerate / validate
```sh
python3 generate_library.py   # rebuild scripts + MANIFEST.json + README
python3 validate.py           # syntax + header/purpose/trigger checks
```

## Command tree
```
01-samsung-termux/  (24 scripts) — Samsung / Termux
  samsung-battery-check.py  [readonly] -> 01-samsung-termux/samsung-storage-audit
  samsung-storage-audit.py  [readonly] -> 01-samsung-termux/samsung-boot-hook-status
  samsung-boot-hook-status.py  [readonly] -> 01-samsung-termux/samsung-boot-hook-install
  samsung-boot-hook-install.py  [gated] -> 01-samsung-termux/samsung-sshd-keyonly-check
  samsung-sshd-keyonly-check.py  [readonly] -> 01-samsung-termux/samsung-mesh-audio-health
  samsung-mesh-audio-health.py  [readonly] -> 01-samsung-termux/samsung-mesh-audio-restart
  samsung-mesh-audio-restart.py  [gated] -> 01-samsung-termux/samsung-guest-apps-audit
  samsung-guest-apps-audit.py  [readonly] -> 01-samsung-termux/samsung-pcapdroid-check
  samsung-pcapdroid-check.py  [readonly] -> 01-samsung-termux/samsung-wake-lock-keeper
  samsung-wake-lock-keeper.py  [local] -> 01-samsung-termux/samsung-notification-digest
  samsung-notification-digest.py  [readonly] -> 01-samsung-termux/samsung-usb-storage-guard
  samsung-usb-storage-guard.py  [readonly] -> 01-samsung-termux/termux-battery-check
  termux-battery-check.sh  [readonly] -> 01-samsung-termux/termux-storage-audit
  termux-storage-audit.sh  [readonly] -> 01-samsung-termux/termux-boot-hook-status
  termux-boot-hook-status.sh  [readonly] -> 01-samsung-termux/termux-boot-hook-install
  termux-boot-hook-install.sh  [gated] -> 01-samsung-termux/termux-sshd-keyonly-check
  termux-sshd-keyonly-check.sh  [readonly] -> 01-samsung-termux/termux-mesh-audio-health
  termux-mesh-audio-health.sh  [readonly] -> 01-samsung-termux/termux-mesh-audio-restart
  termux-mesh-audio-restart.sh  [gated] -> 01-samsung-termux/termux-guest-apps-audit
  termux-guest-apps-audit.sh  [readonly] -> 01-samsung-termux/termux-pcapdroid-check
  termux-pcapdroid-check.sh  [readonly] -> 01-samsung-termux/termux-wake-lock-keeper
  termux-wake-lock-keeper.sh  [local] -> 01-samsung-termux/termux-notification-digest
  termux-notification-digest.sh  [readonly] -> 01-samsung-termux/termux-usb-storage-guard
  termux-usb-storage-guard.sh  [readonly] -> 01-samsung-termux/samsung-battery-check
02-gaiaswindow-windows/  (24 scripts) — gaiaswindow Windows
  gaiaswindow-firewall-audit.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-defender-status
  gaiaswindow-defender-status.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-defender-quick-scan
  gaiaswindow-defender-quick-scan.ps1  [gated] -> 02-gaiaswindow-windows/gaiaswindow-listener-census
  gaiaswindow-listener-census.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-legacy-services-check
  gaiaswindow-legacy-services-check.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-shares-audit
  gaiaswindow-shares-audit.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-accounts-audit
  gaiaswindow-accounts-audit.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-startup-audit
  gaiaswindow-startup-audit.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-wifi-radio-check
  gaiaswindow-wifi-radio-check.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-ics-peer-check
  gaiaswindow-ics-peer-check.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-bitlocker-status
  gaiaswindow-bitlocker-status.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-pwa-entry-gate
  gaiaswindow-pwa-entry-gate.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-ssh-firewall-audit
  gaiaswindow-ssh-firewall-audit.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-ssh-defender-status
  gaiaswindow-ssh-defender-status.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-ssh-defender-quick-scan
  gaiaswindow-ssh-defender-quick-scan.ps1  [gated] -> 02-gaiaswindow-windows/gaiaswindow-ssh-listener-census
  gaiaswindow-ssh-listener-census.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-ssh-legacy-services-check
  gaiaswindow-ssh-legacy-services-check.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-ssh-shares-audit
  gaiaswindow-ssh-shares-audit.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-ssh-accounts-audit
  gaiaswindow-ssh-accounts-audit.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-ssh-startup-audit
  gaiaswindow-ssh-startup-audit.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-ssh-wifi-radio-check
  gaiaswindow-ssh-wifi-radio-check.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-ssh-ics-peer-check
  gaiaswindow-ssh-ics-peer-check.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-ssh-bitlocker-status
  gaiaswindow-ssh-bitlocker-status.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-ssh-pwa-entry-gate
  gaiaswindow-ssh-pwa-entry-gate.ps1  [readonly] -> 02-gaiaswindow-windows/gaiaswindow-firewall-audit
03-macbook-bigsur/  (24 scripts) — MacBook Big Sur
  macbook-bootstrap-report.sh  [readonly] -> 03-macbook-bigsur/macbook-remote-login-check
  macbook-remote-login-check.sh  [readonly] -> 03-macbook-bigsur/macbook-golden-gate-mount
  macbook-golden-gate-mount.sh  [gated] -> 03-macbook-bigsur/macbook-golden-gate-verify
  macbook-golden-gate-verify.sh  [readonly] -> 03-macbook-bigsur/macbook-muse-dmg-floor
  macbook-muse-dmg-floor.sh  [readonly] -> 03-macbook-bigsur/macbook-audio-install-check
  macbook-audio-install-check.sh  [readonly] -> 03-macbook-bigsur/macbook-airplay-discovery
  macbook-airplay-discovery.sh  [readonly] -> 03-macbook-bigsur/macbook-nasmesh-mount
  macbook-nasmesh-mount.sh  [gated] -> 03-macbook-bigsur/macbook-spatial-snapshot
  macbook-spatial-snapshot.sh  [local] -> 03-macbook-bigsur/macbook-magicbrowser-launch
  macbook-magicbrowser-launch.sh  [local] -> 03-macbook-bigsur/macbook-mxt-image-plan
  macbook-mxt-image-plan.sh  [readonly] -> 03-macbook-bigsur/macbook-time-machine-status
  macbook-time-machine-status.sh  [readonly] -> 03-macbook-bigsur/macbook-satellite-bootstrap-report
  macbook-satellite-bootstrap-report.py  [readonly] -> 03-macbook-bigsur/macbook-satellite-remote-login-check
  macbook-satellite-remote-login-check.py  [readonly] -> 03-macbook-bigsur/macbook-satellite-golden-gate-mount
  macbook-satellite-golden-gate-mount.py  [gated] -> 03-macbook-bigsur/macbook-satellite-golden-gate-verify
  macbook-satellite-golden-gate-verify.py  [readonly] -> 03-macbook-bigsur/macbook-satellite-muse-dmg-floor
  macbook-satellite-muse-dmg-floor.py  [readonly] -> 03-macbook-bigsur/macbook-satellite-audio-install-check
  macbook-satellite-audio-install-check.py  [readonly] -> 03-macbook-bigsur/macbook-satellite-airplay-discovery
  macbook-satellite-airplay-discovery.py  [readonly] -> 03-macbook-bigsur/macbook-satellite-nasmesh-mount
  macbook-satellite-nasmesh-mount.py  [gated] -> 03-macbook-bigsur/macbook-satellite-spatial-snapshot
  macbook-satellite-spatial-snapshot.py  [local] -> 03-macbook-bigsur/macbook-satellite-magicbrowser-launch
  macbook-satellite-magicbrowser-launch.py  [local] -> 03-macbook-bigsur/macbook-satellite-mxt-image-plan
  macbook-satellite-mxt-image-plan.py  [readonly] -> 03-macbook-bigsur/macbook-satellite-time-machine-status
  macbook-satellite-time-machine-status.py  [readonly] -> 03-macbook-bigsur/macbook-bootstrap-report
04-chromebook-penguin/  (24 scripts) — Chromebook / penguin
  chromebook-reachability-check.py  [readonly] -> 04-chromebook-penguin/chromebook-tow-plan
  chromebook-tow-plan.py  [readonly] -> 04-chromebook-penguin/chromebook-storageless-audit
  chromebook-storageless-audit.py  [readonly] -> 04-chromebook-penguin/chromebook-wireplumber-check
  chromebook-wireplumber-check.py  [readonly] -> 04-chromebook-penguin/chromebook-reverse-audio-null
  chromebook-reverse-audio-null.py  [gated] -> 04-chromebook-penguin/chromebook-muse-intake-check
  chromebook-muse-intake-check.py  [readonly] -> 04-chromebook-penguin/chromebook-reset-gate
  chromebook-reset-gate.py  [readonly] -> 04-chromebook-penguin/chromebook-ssh-key-exchange
  chromebook-ssh-key-exchange.py  [gated] -> 04-chromebook-penguin/chromebook-lan-sweep
  chromebook-lan-sweep.py  [readonly] -> 04-chromebook-penguin/chromebook-sentinel-sweep
  chromebook-sentinel-sweep.py  [readonly] -> 04-chromebook-penguin/chromebook-phison-scan-plan
  chromebook-phison-scan-plan.py  [readonly] -> 04-chromebook-penguin/chromebook-disk-space-report
  chromebook-disk-space-report.py  [readonly] -> 04-chromebook-penguin/penguin-reachability-check
  penguin-reachability-check.sh  [readonly] -> 04-chromebook-penguin/penguin-tow-plan
  penguin-tow-plan.sh  [readonly] -> 04-chromebook-penguin/penguin-storageless-audit
  penguin-storageless-audit.sh  [readonly] -> 04-chromebook-penguin/penguin-wireplumber-check
  penguin-wireplumber-check.sh  [readonly] -> 04-chromebook-penguin/penguin-reverse-audio-null
  penguin-reverse-audio-null.sh  [gated] -> 04-chromebook-penguin/penguin-muse-intake-check
  penguin-muse-intake-check.sh  [readonly] -> 04-chromebook-penguin/penguin-reset-gate
  penguin-reset-gate.sh  [readonly] -> 04-chromebook-penguin/penguin-ssh-key-exchange
  penguin-ssh-key-exchange.sh  [gated] -> 04-chromebook-penguin/penguin-lan-sweep
  penguin-lan-sweep.sh  [readonly] -> 04-chromebook-penguin/penguin-sentinel-sweep
  penguin-sentinel-sweep.sh  [readonly] -> 04-chromebook-penguin/penguin-phison-scan-plan
  penguin-phison-scan-plan.sh  [readonly] -> 04-chromebook-penguin/penguin-disk-space-report
  penguin-disk-space-report.sh  [readonly] -> 04-chromebook-penguin/chromebook-reachability-check
05-firetv-roku/  (24 scripts) — Fire TV / Roku
  firetv-receiver-health.py  [readonly] -> 05-firetv-roku/firetv-adb-posture
  firetv-adb-posture.py  [readonly] -> 05-firetv-roku/firetv-alexa-leg-check
  firetv-alexa-leg-check.py  [readonly] -> 05-firetv-roku/firetv-ecp-device-info
  firetv-ecp-device-info.py  [readonly] -> 05-firetv-roku/firetv-ecp-apps-list
  firetv-ecp-apps-list.py  [readonly] -> 05-firetv-roku/firetv-dev-mode-status
  firetv-dev-mode-status.py  [readonly] -> 05-firetv-roku/firetv-beacon-status
  firetv-beacon-status.py  [readonly] -> 05-firetv-roku/firetv-streaming-ports
  firetv-streaming-ports.py  [readonly] -> 05-firetv-roku/firetv-cec-check
  firetv-cec-check.py  [readonly] -> 05-firetv-roku/firetv-firmware-report
  firetv-firmware-report.py  [readonly] -> 05-firetv-roku/firetv-guest-isolation
  firetv-guest-isolation.py  [readonly] -> 05-firetv-roku/firetv-power-state
  firetv-power-state.py  [readonly] -> 05-firetv-roku/roku-receiver-health
  roku-receiver-health.py  [readonly] -> 05-firetv-roku/roku-adb-posture
  roku-adb-posture.py  [readonly] -> 05-firetv-roku/roku-alexa-leg-check
  roku-alexa-leg-check.py  [readonly] -> 05-firetv-roku/roku-ecp-device-info
  roku-ecp-device-info.py  [readonly] -> 05-firetv-roku/roku-ecp-apps-list
  roku-ecp-apps-list.py  [readonly] -> 05-firetv-roku/roku-dev-mode-status
  roku-dev-mode-status.py  [readonly] -> 05-firetv-roku/roku-beacon-status
  roku-beacon-status.py  [readonly] -> 05-firetv-roku/roku-streaming-ports
  roku-streaming-ports.py  [readonly] -> 05-firetv-roku/roku-cec-check
  roku-cec-check.py  [readonly] -> 05-firetv-roku/roku-firmware-report
  roku-firmware-report.py  [readonly] -> 05-firetv-roku/roku-guest-isolation
  roku-guest-isolation.py  [readonly] -> 05-firetv-roku/roku-power-state
  roku-power-state.py  [readonly] -> 05-firetv-roku/firetv-receiver-health
06-nasmesh-storage/  (24 scripts) — NASMesh / storage
  nasmesh-inventory.py  [readonly] -> 06-nasmesh-storage/nasmesh-merkle-verify
  nasmesh-merkle-verify.py  [readonly] -> 06-nasmesh-storage/nasmesh-samba-status
  nasmesh-samba-status.py  [readonly] -> 06-nasmesh-storage/nasmesh-sync-queue
  nasmesh-sync-queue.py  [readonly] -> 06-nasmesh-storage/nasmesh-copy-only-pull
  nasmesh-copy-only-pull.py  [gated] -> 06-nasmesh-storage/nasmesh-free-space-guard
  nasmesh-free-space-guard.py  [readonly] -> 06-nasmesh-storage/nasmesh-duplicate-finder
  nasmesh-duplicate-finder.py  [readonly] -> 06-nasmesh-storage/nasmesh-snapshot-manifest
  nasmesh-snapshot-manifest.py  [local] -> 06-nasmesh-storage/nasmesh-restore-plan
  nasmesh-restore-plan.py  [readonly] -> 06-nasmesh-storage/nasmesh-sd-health
  nasmesh-sd-health.py  [readonly] -> 06-nasmesh-storage/nasmesh-share-permissions
  nasmesh-share-permissions.py  [readonly] -> 06-nasmesh-storage/nasmesh-cold-copy-check
  nasmesh-cold-copy-check.py  [readonly] -> 06-nasmesh-storage/gaianas-inventory
  gaianas-inventory.sh  [readonly] -> 06-nasmesh-storage/gaianas-merkle-verify
  gaianas-merkle-verify.sh  [readonly] -> 06-nasmesh-storage/gaianas-samba-status
  gaianas-samba-status.sh  [readonly] -> 06-nasmesh-storage/gaianas-sync-queue
  gaianas-sync-queue.sh  [readonly] -> 06-nasmesh-storage/gaianas-copy-only-pull
  gaianas-copy-only-pull.sh  [gated] -> 06-nasmesh-storage/gaianas-free-space-guard
  gaianas-free-space-guard.sh  [readonly] -> 06-nasmesh-storage/gaianas-duplicate-finder
  gaianas-duplicate-finder.sh  [readonly] -> 06-nasmesh-storage/gaianas-snapshot-manifest
  gaianas-snapshot-manifest.sh  [local] -> 06-nasmesh-storage/gaianas-restore-plan
  gaianas-restore-plan.sh  [readonly] -> 06-nasmesh-storage/gaianas-sd-health
  gaianas-sd-health.sh  [readonly] -> 06-nasmesh-storage/gaianas-share-permissions
  gaianas-share-permissions.sh  [readonly] -> 06-nasmesh-storage/gaianas-cold-copy-check
  gaianas-cold-copy-check.sh  [readonly] -> 06-nasmesh-storage/nasmesh-inventory
07-audio-hub/  (24 scripts) — Audio hub (Samsung + Fire TV receivers)
  audio-hub-endpoint-registry.py  [readonly] -> 07-audio-hub/audio-hub-route-plan
  audio-hub-route-plan.py  [readonly] -> 07-audio-hub/audio-hub-route-verify
  audio-hub-route-verify.py  [readonly] -> 07-audio-hub/audio-hub-receiver-health
  audio-hub-receiver-health.py  [readonly] -> 07-audio-hub/audio-hub-catalog-list
  audio-hub-catalog-list.py  [readonly] -> 07-audio-hub/audio-hub-spatial-render
  audio-hub-spatial-render.py  [local] -> 07-audio-hub/audio-hub-bluetooth-bonds
  audio-hub-bluetooth-bonds.py  [readonly] -> 07-audio-hub/audio-hub-airfoil-speakers
  audio-hub-airfoil-speakers.py  [readonly] -> 07-audio-hub/audio-hub-sink-trigger
  audio-hub-sink-trigger.py  [gated] -> 07-audio-hub/audio-hub-voice-route-parse
  audio-hub-voice-route-parse.py  [readonly] -> 07-audio-hub/audio-hub-synth-lane-test
  audio-hub-synth-lane-test.py  [local] -> 07-audio-hub/audio-hub-port-collision-check
  audio-hub-port-collision-check.py  [readonly] -> 07-audio-hub/echo-dot-endpoint-registry
  echo-dot-endpoint-registry.py  [readonly] -> 07-audio-hub/echo-dot-route-plan
  echo-dot-route-plan.py  [readonly] -> 07-audio-hub/echo-dot-route-verify
  echo-dot-route-verify.py  [readonly] -> 07-audio-hub/echo-dot-receiver-health
  echo-dot-receiver-health.py  [readonly] -> 07-audio-hub/echo-dot-catalog-list
  echo-dot-catalog-list.py  [readonly] -> 07-audio-hub/echo-dot-spatial-render
  echo-dot-spatial-render.py  [local] -> 07-audio-hub/echo-dot-bluetooth-bonds
  echo-dot-bluetooth-bonds.py  [readonly] -> 07-audio-hub/echo-dot-airfoil-speakers
  echo-dot-airfoil-speakers.py  [readonly] -> 07-audio-hub/echo-dot-sink-trigger
  echo-dot-sink-trigger.py  [gated] -> 07-audio-hub/echo-dot-voice-route-parse
  echo-dot-voice-route-parse.py  [readonly] -> 07-audio-hub/echo-dot-synth-lane-test
  echo-dot-synth-lane-test.py  [local] -> 07-audio-hub/echo-dot-port-collision-check
  echo-dot-port-collision-check.py  [readonly] -> 07-audio-hub/audio-hub-endpoint-registry
08-nexus-studio/  (24 scripts) — Nexus Studio
  nexus-studio-health-check.py  [readonly] -> 08-nexus-studio/nexus-studio-plugin-inventory
  nexus-studio-plugin-inventory.py  [readonly] -> 08-nexus-studio/nexus-studio-structure-list
  nexus-studio-structure-list.py  [readonly] -> 08-nexus-studio/nexus-studio-structure-run
  nexus-studio-structure-run.py  [gated] -> 08-nexus-studio/nexus-studio-node-grid
  nexus-studio-node-grid.py  [readonly] -> 08-nexus-studio/nexus-studio-satellite-enroll
  nexus-studio-satellite-enroll.py  [gated] -> 08-nexus-studio/nexus-studio-profile-generate
  nexus-studio-profile-generate.py  [local] -> 08-nexus-studio/nexus-studio-defensive-sweep
  nexus-studio-defensive-sweep.py  [readonly] -> 08-nexus-studio/nexus-studio-snapshot-merkle
  nexus-studio-snapshot-merkle.py  [local] -> 08-nexus-studio/nexus-studio-domino-apply
  nexus-studio-domino-apply.py  [gated] -> 08-nexus-studio/nexus-studio-stagehand-plan
  nexus-studio-stagehand-plan.py  [readonly] -> 08-nexus-studio/nexus-studio-beta-gates
  nexus-studio-beta-gates.py  [readonly] -> 08-nexus-studio/automator-trove-health-check
  automator-trove-health-check.py  [readonly] -> 08-nexus-studio/automator-trove-plugin-inventory
  automator-trove-plugin-inventory.py  [readonly] -> 08-nexus-studio/automator-trove-structure-list
  automator-trove-structure-list.py  [readonly] -> 08-nexus-studio/automator-trove-structure-run
  automator-trove-structure-run.py  [gated] -> 08-nexus-studio/automator-trove-node-grid
  automator-trove-node-grid.py  [readonly] -> 08-nexus-studio/automator-trove-satellite-enroll
  automator-trove-satellite-enroll.py  [gated] -> 08-nexus-studio/automator-trove-profile-generate
  automator-trove-profile-generate.py  [local] -> 08-nexus-studio/automator-trove-defensive-sweep
  automator-trove-defensive-sweep.py  [readonly] -> 08-nexus-studio/automator-trove-snapshot-merkle
  automator-trove-snapshot-merkle.py  [local] -> 08-nexus-studio/automator-trove-domino-apply
  automator-trove-domino-apply.py  [gated] -> 08-nexus-studio/automator-trove-stagehand-plan
  automator-trove-stagehand-plan.py  [readonly] -> 08-nexus-studio/automator-trove-beta-gates
  automator-trove-beta-gates.py  [readonly] -> 08-nexus-studio/nexus-studio-health-check
09-github-sync/  (24 scripts) — GitHub / nexus-repo-sync
  nexus-repo-sync-head-check.py  [readonly] -> 09-github-sync/nexus-repo-sync-staging-verify
  nexus-repo-sync-staging-verify.py  [readonly] -> 09-github-sync/nexus-repo-sync-push-plan
  nexus-repo-sync-push-plan.py  [readonly] -> 09-github-sync/nexus-repo-sync-push-apply
  nexus-repo-sync-push-apply.py  [gated] -> 09-github-sync/nexus-repo-sync-read-back-verify
  nexus-repo-sync-read-back-verify.py  [readonly] -> 09-github-sync/nexus-repo-sync-org-login-check
  nexus-repo-sync-org-login-check.py  [readonly] -> 09-github-sync/nexus-repo-sync-fork-plan
  nexus-repo-sync-fork-plan.py  [readonly] -> 09-github-sync/nexus-repo-sync-scriptures-stage
  nexus-repo-sync-scriptures-stage.py  [local] -> 09-github-sync/nexus-repo-sync-repo-inventory
  nexus-repo-sync-repo-inventory.py  [readonly] -> 09-github-sync/nexus-repo-sync-actions-status
  nexus-repo-sync-actions-status.py  [readonly] -> 09-github-sync/nexus-repo-sync-release-tag-plan
  nexus-repo-sync-release-tag-plan.py  [readonly] -> 09-github-sync/nexus-repo-sync-secret-scan
  nexus-repo-sync-secret-scan.py  [readonly] -> 09-github-sync/github-org-head-check
  github-org-head-check.py  [readonly] -> 09-github-sync/github-org-staging-verify
  github-org-staging-verify.py  [readonly] -> 09-github-sync/github-org-push-plan
  github-org-push-plan.py  [readonly] -> 09-github-sync/github-org-push-apply
  github-org-push-apply.py  [gated] -> 09-github-sync/github-org-read-back-verify
  github-org-read-back-verify.py  [readonly] -> 09-github-sync/github-org-org-login-check
  github-org-org-login-check.py  [readonly] -> 09-github-sync/github-org-fork-plan
  github-org-fork-plan.py  [readonly] -> 09-github-sync/github-org-scriptures-stage
  github-org-scriptures-stage.py  [local] -> 09-github-sync/github-org-repo-inventory
  github-org-repo-inventory.py  [readonly] -> 09-github-sync/github-org-actions-status
  github-org-actions-status.py  [readonly] -> 09-github-sync/github-org-release-tag-plan
  github-org-release-tag-plan.py  [readonly] -> 09-github-sync/github-org-secret-scan
  github-org-secret-scan.py  [readonly] -> 09-github-sync/nexus-repo-sync-head-check
10-network-catalog/  (24 scripts) — Network catalog
  home-lan-device-census.py  [readonly] -> 10-network-catalog/home-lan-join-watch
  home-lan-join-watch.py  [readonly] -> 10-network-catalog/home-lan-silent-suspect-check
  home-lan-silent-suspect-check.py  [readonly] -> 10-network-catalog/home-lan-dye-identity-test
  home-lan-dye-identity-test.py  [readonly] -> 10-network-catalog/home-lan-gateway-posture
  home-lan-gateway-posture.py  [readonly] -> 10-network-catalog/home-lan-ble-catalog
  home-lan-ble-catalog.py  [readonly] -> 10-network-catalog/home-lan-bluetooth-strangers
  home-lan-bluetooth-strangers.py  [readonly] -> 10-network-catalog/home-lan-port-census
  home-lan-port-census.py  [readonly] -> 10-network-catalog/home-lan-wol-plan
  home-lan-wol-plan.py  [readonly] -> 10-network-catalog/home-lan-wol-send
  home-lan-wol-send.py  [gated] -> 10-network-catalog/home-lan-muxproxy-status
  home-lan-muxproxy-status.py  [readonly] -> 10-network-catalog/home-lan-hostile-posture-audit
  home-lan-hostile-posture-audit.py  [readonly] -> 10-network-catalog/tailnet-device-census
  tailnet-device-census.py  [readonly] -> 10-network-catalog/tailnet-join-watch
  tailnet-join-watch.py  [readonly] -> 10-network-catalog/tailnet-silent-suspect-check
  tailnet-silent-suspect-check.py  [readonly] -> 10-network-catalog/tailnet-dye-identity-test
  tailnet-dye-identity-test.py  [readonly] -> 10-network-catalog/tailnet-gateway-posture
  tailnet-gateway-posture.py  [readonly] -> 10-network-catalog/tailnet-ble-catalog
  tailnet-ble-catalog.py  [readonly] -> 10-network-catalog/tailnet-bluetooth-strangers
  tailnet-bluetooth-strangers.py  [readonly] -> 10-network-catalog/tailnet-port-census
  tailnet-port-census.py  [readonly] -> 10-network-catalog/tailnet-wol-plan
  tailnet-wol-plan.py  [readonly] -> 10-network-catalog/tailnet-wol-send
  tailnet-wol-send.py  [gated] -> 10-network-catalog/tailnet-muxproxy-status
  tailnet-muxproxy-status.py  [readonly] -> 10-network-catalog/tailnet-hostile-posture-audit
  tailnet-hostile-posture-audit.py  [readonly] -> 10-network-catalog/home-lan-device-census
11-security-sanitize/  (24 scripts) — Security / sanitize gates
  security-entry-gate-board.py  [readonly] -> 11-security-sanitize/security-entry-guest-assistant-audit
  security-entry-guest-assistant-audit.py  [readonly] -> 11-security-sanitize/security-entry-credential-hygiene
  security-entry-credential-hygiene.py  [readonly] -> 11-security-sanitize/security-entry-private-key-rotation
  security-entry-private-key-rotation.py  [readonly] -> 11-security-sanitize/security-entry-mxt-guard
  security-entry-mxt-guard.py  [readonly] -> 11-security-sanitize/security-entry-download-hash-check
  security-entry-download-hash-check.py  [readonly] -> 11-security-sanitize/security-entry-account-questions
  security-entry-account-questions.py  [readonly] -> 11-security-sanitize/security-entry-google-one-status
  security-entry-google-one-status.py  [readonly] -> 11-security-sanitize/security-entry-firewall-baseline-diff
  security-entry-firewall-baseline-diff.py  [readonly] -> 11-security-sanitize/security-entry-ssh-hardening-check
  security-entry-ssh-hardening-check.py  [readonly] -> 11-security-sanitize/security-entry-storage-deletion-plan
  security-entry-storage-deletion-plan.py  [readonly] -> 11-security-sanitize/security-entry-storage-deletion-apply
  security-entry-storage-deletion-apply.py  [gated] -> 11-security-sanitize/sanitize-gate-board
  sanitize-gate-board.py  [readonly] -> 11-security-sanitize/sanitize-guest-assistant-audit
  sanitize-guest-assistant-audit.py  [readonly] -> 11-security-sanitize/sanitize-credential-hygiene
  sanitize-credential-hygiene.py  [readonly] -> 11-security-sanitize/sanitize-private-key-rotation
  sanitize-private-key-rotation.py  [readonly] -> 11-security-sanitize/sanitize-mxt-guard
  sanitize-mxt-guard.py  [readonly] -> 11-security-sanitize/sanitize-download-hash-check
  sanitize-download-hash-check.py  [readonly] -> 11-security-sanitize/sanitize-account-questions
  sanitize-account-questions.py  [readonly] -> 11-security-sanitize/sanitize-google-one-status
  sanitize-google-one-status.py  [readonly] -> 11-security-sanitize/sanitize-firewall-baseline-diff
  sanitize-firewall-baseline-diff.py  [readonly] -> 11-security-sanitize/sanitize-ssh-hardening-check
  sanitize-ssh-hardening-check.py  [readonly] -> 11-security-sanitize/sanitize-storage-deletion-plan
  sanitize-storage-deletion-plan.py  [readonly] -> 11-security-sanitize/sanitize-storage-deletion-apply
  sanitize-storage-deletion-apply.py  [gated] -> 11-security-sanitize/security-entry-gate-board
12-backups-snapshots/  (24 scripts) — Backups / snapshots
  sentinel-backup-backup-status.py  [readonly] -> 12-backups-snapshots/sentinel-backup-mirror-plan
  sentinel-backup-mirror-plan.py  [readonly] -> 12-backups-snapshots/sentinel-backup-mirror-apply
  sentinel-backup-mirror-apply.py  [gated] -> 12-backups-snapshots/sentinel-backup-snapshot-create
  sentinel-backup-snapshot-create.py  [local] -> 12-backups-snapshots/sentinel-backup-snapshot-verify
  sentinel-backup-snapshot-verify.py  [readonly] -> 12-backups-snapshots/sentinel-backup-restore-drill
  sentinel-backup-restore-drill.py  [local] -> 12-backups-snapshots/sentinel-backup-drive-copy-check
  sentinel-backup-drive-copy-check.py  [readonly] -> 12-backups-snapshots/sentinel-backup-cold-storage-rotate
  sentinel-backup-cold-storage-rotate.py  [readonly] -> 12-backups-snapshots/sentinel-backup-image-media-plan
  sentinel-backup-image-media-plan.py  [readonly] -> 12-backups-snapshots/sentinel-backup-image-media-apply
  sentinel-backup-image-media-apply.py  [gated] -> 12-backups-snapshots/sentinel-backup-retention-audit
  sentinel-backup-retention-audit.py  [readonly] -> 12-backups-snapshots/sentinel-backup-recovery-key-check
  sentinel-backup-recovery-key-check.py  [readonly] -> 12-backups-snapshots/snapshot-backup-status
  snapshot-backup-status.py  [readonly] -> 12-backups-snapshots/snapshot-mirror-plan
  snapshot-mirror-plan.py  [readonly] -> 12-backups-snapshots/snapshot-mirror-apply
  snapshot-mirror-apply.py  [gated] -> 12-backups-snapshots/snapshot-snapshot-create
  snapshot-snapshot-create.py  [local] -> 12-backups-snapshots/snapshot-snapshot-verify
  snapshot-snapshot-verify.py  [readonly] -> 12-backups-snapshots/snapshot-restore-drill
  snapshot-restore-drill.py  [local] -> 12-backups-snapshots/snapshot-drive-copy-check
  snapshot-drive-copy-check.py  [readonly] -> 12-backups-snapshots/snapshot-cold-storage-rotate
  snapshot-cold-storage-rotate.py  [readonly] -> 12-backups-snapshots/snapshot-image-media-plan
  snapshot-image-media-plan.py  [readonly] -> 12-backups-snapshots/snapshot-image-media-apply
  snapshot-image-media-apply.py  [gated] -> 12-backups-snapshots/snapshot-retention-audit
  snapshot-retention-audit.py  [readonly] -> 12-backups-snapshots/snapshot-recovery-key-check
  snapshot-recovery-key-check.py  [readonly] -> 12-backups-snapshots/sentinel-backup-backup-status
13-media-library/  (24 scripts) — Media library
  media-library-catalog-scan.py  [readonly] -> 13-media-library/media-library-duplicate-media
  media-library-duplicate-media.py  [readonly] -> 13-media-library/media-library-format-census
  media-library-format-census.py  [readonly] -> 13-media-library/media-library-spatial-render-queue
  media-library-spatial-render-queue.py  [local] -> 13-media-library/media-library-playlist-build
  media-library-playlist-build.py  [local] -> 13-media-library/media-library-cover-art-audit
  media-library-cover-art-audit.py  [readonly] -> 13-media-library/media-library-loudness-report
  media-library-loudness-report.py  [readonly] -> 13-media-library/media-library-archive-plan
  media-library-archive-plan.py  [readonly] -> 13-media-library/media-library-phone-media-pull
  media-library-phone-media-pull.py  [readonly] -> 13-media-library/media-library-video-transcode-plan
  media-library-video-transcode-plan.py  [readonly] -> 13-media-library/media-library-subtitle-audit
  media-library-subtitle-audit.py  [readonly] -> 13-media-library/media-library-recent-additions
  media-library-recent-additions.py  [readonly] -> 13-media-library/mesh-audio-catalog-catalog-scan
  mesh-audio-catalog-catalog-scan.py  [readonly] -> 13-media-library/mesh-audio-catalog-duplicate-media
  mesh-audio-catalog-duplicate-media.py  [readonly] -> 13-media-library/mesh-audio-catalog-format-census
  mesh-audio-catalog-format-census.py  [readonly] -> 13-media-library/mesh-audio-catalog-spatial-render-queue
  mesh-audio-catalog-spatial-render-queue.py  [local] -> 13-media-library/mesh-audio-catalog-playlist-build
  mesh-audio-catalog-playlist-build.py  [local] -> 13-media-library/mesh-audio-catalog-cover-art-audit
  mesh-audio-catalog-cover-art-audit.py  [readonly] -> 13-media-library/mesh-audio-catalog-loudness-report
  mesh-audio-catalog-loudness-report.py  [readonly] -> 13-media-library/mesh-audio-catalog-archive-plan
  mesh-audio-catalog-archive-plan.py  [readonly] -> 13-media-library/mesh-audio-catalog-phone-media-pull
  mesh-audio-catalog-phone-media-pull.py  [readonly] -> 13-media-library/mesh-audio-catalog-video-transcode-plan
  mesh-audio-catalog-video-transcode-plan.py  [readonly] -> 13-media-library/mesh-audio-catalog-subtitle-audit
  mesh-audio-catalog-subtitle-audit.py  [readonly] -> 13-media-library/mesh-audio-catalog-recent-additions
  mesh-audio-catalog-recent-additions.py  [readonly] -> 13-media-library/media-library-catalog-scan
14-headless-hub-iphone/  (24 scripts) — Headless devices / hub / iPhone screen
  headless-roster-roster-list.py  [readonly] -> 14-headless-hub-iphone/headless-roster-bring-up-plan
  headless-roster-bring-up-plan.py  [readonly] -> 14-headless-hub-iphone/headless-roster-battery-safety-check
  headless-roster-battery-safety-check.py  [readonly] -> 14-headless-hub-iphone/headless-roster-hub-chain-identify
  headless-roster-hub-chain-identify.py  [readonly] -> 14-headless-hub-iphone/headless-roster-iphone-screen-plan
  headless-roster-iphone-screen-plan.py  [readonly] -> 14-headless-hub-iphone/headless-roster-iphone-trust-check
  headless-roster-iphone-trust-check.py  [readonly] -> 14-headless-hub-iphone/headless-roster-sd-adapter-guard
  headless-roster-sd-adapter-guard.py  [readonly] -> 14-headless-hub-iphone/headless-roster-capture-card-check
  headless-roster-capture-card-check.py  [readonly] -> 14-headless-hub-iphone/headless-roster-airplay-mirror-plan
  headless-roster-airplay-mirror-plan.py  [readonly] -> 14-headless-hub-iphone/headless-roster-rca-tablet-enroll
  headless-roster-rca-tablet-enroll.py  [gated] -> 14-headless-hub-iphone/headless-roster-trove-catalog
  headless-roster-trove-catalog.py  [readonly] -> 14-headless-hub-iphone/headless-roster-power-sequence
  headless-roster-power-sequence.py  [readonly] -> 14-headless-hub-iphone/iphone-hub-roster-list
  iphone-hub-roster-list.py  [readonly] -> 14-headless-hub-iphone/iphone-hub-bring-up-plan
  iphone-hub-bring-up-plan.py  [readonly] -> 14-headless-hub-iphone/iphone-hub-battery-safety-check
  iphone-hub-battery-safety-check.py  [readonly] -> 14-headless-hub-iphone/iphone-hub-hub-chain-identify
  iphone-hub-hub-chain-identify.py  [readonly] -> 14-headless-hub-iphone/iphone-hub-iphone-screen-plan
  iphone-hub-iphone-screen-plan.py  [readonly] -> 14-headless-hub-iphone/iphone-hub-iphone-trust-check
  iphone-hub-iphone-trust-check.py  [readonly] -> 14-headless-hub-iphone/iphone-hub-sd-adapter-guard
  iphone-hub-sd-adapter-guard.py  [readonly] -> 14-headless-hub-iphone/iphone-hub-capture-card-check
  iphone-hub-capture-card-check.py  [readonly] -> 14-headless-hub-iphone/iphone-hub-airplay-mirror-plan
  iphone-hub-airplay-mirror-plan.py  [readonly] -> 14-headless-hub-iphone/iphone-hub-rca-tablet-enroll
  iphone-hub-rca-tablet-enroll.py  [gated] -> 14-headless-hub-iphone/iphone-hub-trove-catalog
  iphone-hub-trove-catalog.py  [readonly] -> 14-headless-hub-iphone/iphone-hub-power-sequence
  iphone-hub-power-sequence.py  [readonly] -> 14-headless-hub-iphone/headless-roster-roster-list
15-pxe-acer-optiplex/  (24 scripts) — PXE / Acer / OptiPlex
  acer-pxe-pxe-island-status.py  [readonly] -> 15-pxe-acer-optiplex/acer-pxe-pxe-menu-check
  acer-pxe-pxe-menu-check.py  [readonly] -> 15-pxe-acer-optiplex/acer-pxe-image-inventory
  acer-pxe-image-inventory.py  [readonly] -> 15-pxe-acer-optiplex/acer-pxe-acer-boot-plan
  acer-pxe-acer-boot-plan.py  [readonly] -> 15-pxe-acer-optiplex/acer-pxe-optiplex-enroll
  acer-pxe-optiplex-enroll.py  [gated] -> 15-pxe-acer-optiplex/acer-pxe-optiplex-health
  acer-pxe-optiplex-health.py  [readonly] -> 15-pxe-acer-optiplex/acer-pxe-windows-leg-plan
  acer-pxe-windows-leg-plan.py  [readonly] -> 15-pxe-acer-optiplex/acer-pxe-chromeos-flex-plan
  acer-pxe-chromeos-flex-plan.py  [readonly] -> 15-pxe-acer-optiplex/acer-pxe-ventoy-kit-check
  acer-pxe-ventoy-kit-check.py  [readonly] -> 15-pxe-acer-optiplex/acer-pxe-driver-pack-check
  acer-pxe-driver-pack-check.py  [readonly] -> 15-pxe-acer-optiplex/acer-pxe-segment-audit
  acer-pxe-segment-audit.py  [readonly] -> 15-pxe-acer-optiplex/acer-pxe-imaging-drill
  acer-pxe-imaging-drill.py  [gated] -> 15-pxe-acer-optiplex/optiplex-pxe-island-status
  optiplex-pxe-island-status.py  [readonly] -> 15-pxe-acer-optiplex/optiplex-pxe-menu-check
  optiplex-pxe-menu-check.py  [readonly] -> 15-pxe-acer-optiplex/optiplex-image-inventory
  optiplex-image-inventory.py  [readonly] -> 15-pxe-acer-optiplex/optiplex-acer-boot-plan
  optiplex-acer-boot-plan.py  [readonly] -> 15-pxe-acer-optiplex/optiplex-optiplex-enroll
  optiplex-optiplex-enroll.py  [gated] -> 15-pxe-acer-optiplex/optiplex-optiplex-health
  optiplex-optiplex-health.py  [readonly] -> 15-pxe-acer-optiplex/optiplex-windows-leg-plan
  optiplex-windows-leg-plan.py  [readonly] -> 15-pxe-acer-optiplex/optiplex-chromeos-flex-plan
  optiplex-chromeos-flex-plan.py  [readonly] -> 15-pxe-acer-optiplex/optiplex-ventoy-kit-check
  optiplex-ventoy-kit-check.py  [readonly] -> 15-pxe-acer-optiplex/optiplex-driver-pack-check
  optiplex-driver-pack-check.py  [readonly] -> 15-pxe-acer-optiplex/optiplex-segment-audit
  optiplex-segment-audit.py  [readonly] -> 15-pxe-acer-optiplex/optiplex-imaging-drill
  optiplex-imaging-drill.py  [gated] -> 15-pxe-acer-optiplex/acer-pxe-pxe-island-status
16-profiles-azazel-gaia/  (24 scripts) — Profiles: Azazel / Gaia / Lilith / Nexus (AZAZEL! fish entry)
  azazel-profile-profile-list.fish  [readonly] -> 16-profiles-azazel-gaia/azazel-profile-profile-show
  azazel-profile-profile-show.fish  [readonly] -> 16-profiles-azazel-gaia/azazel-profile-lilith-bundle-check
  azazel-profile-lilith-bundle-check.fish  [readonly] -> 16-profiles-azazel-gaia/azazel-profile-command-tree-index
  azazel-profile-command-tree-index.fish  [local] -> 16-profiles-azazel-gaia/azazel-profile-command-search
  azazel-profile-command-search.fish  [readonly] -> 16-profiles-azazel-gaia/azazel-profile-command-run-plan
  azazel-profile-command-run-plan.fish  [readonly] -> 16-profiles-azazel-gaia/azazel-profile-fish-entry-install
  azazel-profile-fish-entry-install.fish  [gated] -> 16-profiles-azazel-gaia/azazel-profile-hive-env-report
  azazel-profile-hive-env-report.fish  [readonly] -> 16-profiles-azazel-gaia/azazel-profile-header-banner
  azazel-profile-header-banner.fish  [local] -> 16-profiles-azazel-gaia/azazel-profile-persona-check
  azazel-profile-persona-check.fish  [readonly] -> 16-profiles-azazel-gaia/azazel-profile-trigger-map
  azazel-profile-trigger-map.fish  [readonly] -> 16-profiles-azazel-gaia/azazel-profile-profile-backup
  azazel-profile-profile-backup.fish  [local] -> 16-profiles-azazel-gaia/gaia-env-profile-list
  gaia-env-profile-list.fish  [readonly] -> 16-profiles-azazel-gaia/gaia-env-profile-show
  gaia-env-profile-show.fish  [readonly] -> 16-profiles-azazel-gaia/gaia-env-lilith-bundle-check
  gaia-env-lilith-bundle-check.fish  [readonly] -> 16-profiles-azazel-gaia/gaia-env-command-tree-index
  gaia-env-command-tree-index.fish  [local] -> 16-profiles-azazel-gaia/gaia-env-command-search
  gaia-env-command-search.fish  [readonly] -> 16-profiles-azazel-gaia/gaia-env-command-run-plan
  gaia-env-command-run-plan.fish  [readonly] -> 16-profiles-azazel-gaia/gaia-env-fish-entry-install
  gaia-env-fish-entry-install.fish  [gated] -> 16-profiles-azazel-gaia/gaia-env-hive-env-report
  gaia-env-hive-env-report.fish  [readonly] -> 16-profiles-azazel-gaia/gaia-env-header-banner
  gaia-env-header-banner.fish  [local] -> 16-profiles-azazel-gaia/gaia-env-persona-check
  gaia-env-persona-check.fish  [readonly] -> 16-profiles-azazel-gaia/gaia-env-trigger-map
  gaia-env-trigger-map.fish  [readonly] -> 16-profiles-azazel-gaia/gaia-env-profile-backup
  gaia-env-profile-backup.fish  [local] -> 16-profiles-azazel-gaia/azazel-profile-profile-list
```
