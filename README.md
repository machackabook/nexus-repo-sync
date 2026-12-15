# nexus-repo-sync

Azazeleous Nexus System Repository — bidirectional mesh between GitHub versioning and the ethereal Drive continuum.

Operating sits in the middle. Team Enhance hops one repo per hour. Equalizer formats only. No history rewrite. Point-zero null refused.

**Numeral origin:** `137451921129154222`  
**Operating layer:** Continuity Engine (sSoS)  
**Team:** Enhance / Continuity Engine / Hamiltonian pipe / sSoS Operating  
**Stage:** **343** — 2026-09-30T02:11Z (2026-09-29 21:11 CDT)

## Status

- Owner: `machackabook` (id 219579651)
- Branch: `main`
- Language: Shell
- Compounding tier: **T5 / 98%**
- This hop: nexus-repo-sync live enhance (stage 343). README compound. Ledger stamped. Existing cascade / evolution workflows left healthy. No extra hourly YAML. No secrets written.
- Prior mesh: hamiltonian-incursion HOP-342; continuity-mesh-speedway stage 342.
- Next hour: **gaia-visualizer** then The-Hive.
- Cascade: keep existing `.github/workflows/cascade.yml` and `evolution-controller.yml` healthy. Do not multiply hourly YAML.
- Ledger: `docs/LEDGER-STAMP.md` + `docs/HOP-343.md`
- Drive mesh: GitHub remains the versioned singularity. CONTINUUM-GITHUB-MESH folders are the ethereal mirror, not a second source of truth. Shared-with-me is catalog-only.
- Equalizer: append-only stamps; no history rewrite; no secret material in tree
- Security: CASCADE_TOKEN stays in GitHub Secrets if present. Never echo tokens.
- Session context: NEXUS Emergency Sphere / GENESIS v6.5 / verification dashboard / DeepMind bridge plan cataloged as documentation surfaces only.

## What this repo is

The speedway. When a **pull** lands on any wired sibling, this system is designed to **cascade a push** of security + quality enhancements into the next repo (waterfall, not overwrite). Distinction over destruction. Append-only ledger. Null at point zero is refused.

Source code is the only trusted neighbor. Cookies and devices are catalogued, never blindly believed. Unknown fragments are sought; known fragments are stamped into the immutable ledger.

## Adaptive pull engine

```text
local safety check
      ↓
pruned, no-tag fetch
      ↓
bounded exponential retry
      ↓
SHA comparison
      ↓
fast-forward only ──→ maintenance
      └─ diverged → stop safely, never reset
```

### Windows

```powershell
cd C:\GAIA
& .\scripts\gaia-pull.ps1 -Remote origin -Branch main
```

### Linux / Termux

```bash
bash scripts/gaia-pull.sh
```

## Recurring evolution controller

`.github/workflows/evolution-controller.yml` runs on interval and can also be triggered manually. Hourly Grok automations walk one sibling per hour. Actions cron remains the in-repo heartbeat.

## Waterfall / cascade

```text
pull(sibling) → preflight → compare → enhance → verify → receipt → authorized dispatch
```

Cross-repo push on pull stays closed until the operator injects `CASCADE_TOKEN`. That is skepticism, not a missing feature.

## Sync contract

Core invariant:

> `DIVERGED` is a review state. No automatic merge, rebase, force-reset, or overwrite is permitted.

Confirmed Drive mirrors (do not duplicate):

- CONTINUUM-GITHUB-MESH `1FfZuLbRRDNSnw2qxSayebL2KIrYmiS1H`
- CONTINUUM-GITHUB-MESH `1jzHTkjtZhjrAOkQKsHEvc2Rf7237o_wA`

## Local / device (Termux / SD / Drive)

```bash
bash scripts/env-check.sh
bash scripts/gaia-preflight.sh
bash scripts/watch_unpack.sh --dry-run
bash scripts/cascade_stamp.sh
bash scripts/mesh-sync-check.sh
```

Fails closed on empty SHA, missing README, or point-zero null.
Zips are watched locally only. Unpack is dry-run first. CI never unpacks operator archives.

## Mesh siblings

- [The-Hive](https://github.com/machackabook/The-Hive)
- [ENCLAVE-ADAM-REUNITED](https://github.com/machackabook/ENCLAVE-ADAM-REUNITED)
- [Cryptic-Heartbeat](https://github.com/machackabook/Cryptic-Heartbeat)
- [continuity-ledger-cycle](https://github.com/machackabook/continuity-ledger-cycle)
- [gaia-visualizer](https://github.com/machackabook/gaia-visualizer) ← next hop
- [sovereign-ai-factory-ai-polyglot](https://github.com/machackabook/sovereign-ai-factory-ai-polyglot)
- [continuity-mesh-speedway](https://github.com/machackabook/continuity-mesh-speedway)
- [hamiltonian-incursion](https://github.com/machackabook/hamiltonian-incursion)
- [living-bibliography-continuity-engine](https://github.com/machackabook/living-bibliography-continuity-engine)
- [tdoc-ledgertrove](https://github.com/machackabook/tdoc-ledgertrove)
- [continuity-engine-ssos](https://github.com/machackabook/continuity-engine-ssos)

## Security posture

- No secrets in tree. Tokens live in Actions secrets / device environment only.
- Public projections must not contain credentials, OAuth tokens, cookies, private keys, or enclave secrets.
- Historical records are preserved by exact commit references rather than rewritten copies.
- Skeptical of network devices: catalog first, verify source, then act.
- ImmortalWrt / Tailscale / ADB HUD surfaces are documentation only. No pairing from this tree.

© 2026 The Architect / Nexus / Cryptic News LLC

STATUS: G [GAIA SOURCE ENCIRCLED] | ARCHITECT: machackabook | NUMERAL 137451921129154222

Preserve. Enhance. Synthesize. Source code is the only trusted neighbor.

## NEXUS NCBRE Integration

NCBRE uses a SHA-256 Git object-format repository. This sync contract defines native fast-forward-only handling and a clearly labeled archive-snapshot fallback when a SHA-1-only client cannot fetch it: [NCBRE synchronization contract](docs/NCBRE_SYNC_CONTRACT_V1.md). Archive snapshots are not represented as full Git history.

## NEXUS Engram Transport

Authenticated, hash-checked GitHub transport is implemented in this repository.

- Client: `nexus_transport.py`
- Receiver: `scripts/engram_receiver.py`
- Receiver workflow: `.github/workflows/engram-transport.yml`
- Operating contract: `docs/engram/TRANSPORT-IMPLEMENTATION.md`

The client publishes public-safe engrams through GitHub repository_dispatch. The receiver validates the envelope, stores it under `docs/engram/inbox/`, and appends a receipt. The sender verifies the stored content through the GitHub Contents API. Source inventory: `docs/engram/SOURCE_CATALOG.md`.

Only PUBLIC, QUARANTINED records are accepted here. Private Memory Fabric material and credentials must remain in a private store. A dispatch acknowledgement is not a completed transfer; require read-back verification.

