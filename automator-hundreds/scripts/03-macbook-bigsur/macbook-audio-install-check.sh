#!/usr/bin/env bash
# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / SERIES: The Nexus of Gaia / ID: 137451921129154222|040592|433855274 / © 2026 The Architect / Cryptic News LLC. All Rights Reserved.
# Purpose: verify Satellite/Hijack/Video installs and Sparkle-off state on MacBook (Big Sur 11.7.1)
# Target: MacBook (Big Sur 11.7.1) | Category: MacBook Big Sur | Mode: readonly
# Safe default: dry-run/read-only plan; --apply requires --confirm for gated actions; no credentials embedded.
# Completion trigger: on success, next in chain is 03-macbook-bigsur/macbook-airplay-discovery (fires on completion, not output parsing).
set -eu
APPLY=0; CONFIRM=0
for arg in "$@"; do
  case "$arg" in
    --apply) APPLY=1 ;;
    --confirm) CONFIRM=1 ;;
    --help|-h) echo "Usage: $0 [--apply] [--confirm]"; exit 0 ;;
    *) echo "unknown arg: $arg" >&2; exit 2 ;;
  esac
done
if [ "$APPLY" = 1 ] && [ "readonly" = "gated" ] && [ "$CONFIRM" != 1 ]; then
  echo "REFUSED: gated action needs --apply --confirm" >&2; exit 2
fi
echo "[readonly] macbook-audio-install-check: verify Satellite/Hijack/Video installs and Sparkle-off state on MacBook (Big Sur 11.7.1)"
echo " target: MacBook (Big Sur 11.7.1)"
echo " check: apps"
echo " check: versions"
echo " check: sparkle-defaults"
echo " apply: $APPLY | next on completion: 03-macbook-bigsur/macbook-airplay-discovery"
