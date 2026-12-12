# Nexus ProactiveWare — Device Environment Sensor Cluster
Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / SERIES: The Nexus of Gaia / ID: 137451921129154222|040592|433855274
© 2026 The Architect / Cryptic News LLC. All Rights Reserved.

The reverse of malware: **proactiveware**. Visible, owner-installed, defensive.
It watches your own devices and network and alerts you — it does not hide,
exploit, or touch anyone else's systems. Every node can be removed with
`uninstall.sh` / deleting its service.

## What it alerts on (globally, every node -> hub)
- **Port opening/closing** on any node (listening-port diff, 15s cadence)
- **Streaming ports** specifically: RTSP 554, RTMP 1935, Cast 8008/9, Roku 8060,
  Plex 32400, Jellyfin 8096, AirPlay 7000/5000, WebRTC/STUN 3478, UPnP 49152
- **Connection attempts**: new established connections, streaming connections flagged
- **LAN device joins**: new IPs appearing in ARP/neighbor table

## Nodes
| Device | Agent | Persistence |
|---|---|---|
| MacBook Big Sur | core/agent.py | launchd KeepAlive |
| Chromebook @penguin | core/agent.py | systemd user / nohup |
| gaiaswindow | core/agent.py | Scheduled Task auto-restart |
| Samsung | core/agent.py + core/hub.py | Termux:Boot + wake-lock |
| Fire TV Toshiba | devices/firetv/agent.js | node nohup via ADB |

Hub (Samsung, :8891) is the API remote-desktop console: Nexus Studio dashboard
at `/`, `/api/devices`, `/api/alerts`, `/api/heartbeat`, `/api/command`
(allowlisted: snapshot, verify, ping, restart-agent). Token: set `NEXUS_TOKEN`
on hub + agents. LAN/tailnet only — never expose to the public internet.

## Single-repository rule
One GitHub repository is the source of truth:
`github.com/machackabook/nexus-repo-sync` under `proactiveware/`.
Any device holding the project documents runs `bootstrap.sh`: it clones/pulls
the single repo, verifies integrity, installs its own node, and joins the
cluster. A repo created on any device pulls the remaining project and the
other device definitions from that one repository.

## Integrity: SHA-256 + BLAKE2b Merkle tree
`manifest.json` holds per-file SHA-256 and BLAKE2b-256 hashes plus both
Merkle roots. `core/verify.py` checks every file; missing/corrupt files are
**reconstructed** from the repository (git checkout/pull or raw download),
then re-verified. CI (`.github/workflows/verify.yml`) re-checks on every push.

## Vault
`core/vault.py` encrypts project documents/config at rest:
ChaCha20 + HMAC-SHA256 (encrypt-then-MAC), PBKDF2 200k rounds.
Password via `NEXUS_VAULT_PASSWORD` env or prompt — never stored in the repo.
  python3 core/vault.py encrypt config/cluster.json vault/cluster.json.nxv
  python3 core/vault.py decrypt vault/cluster.json.nxv config/cluster.json

## Install (each device, once)
  git clone https://github.com/machackabook/nexus-repo-sync.git
  cd nexus-repo-sync/proactiveware && bash bootstrap.sh
The installer ends; the agent does not. It restarts on boot/logon and
self-heals its files from the repository.
