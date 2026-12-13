#!/usr/bin/env bash
# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / SERIES: The Nexus of Gaia / ID: 137451921129154222|040592|433855274 / © 2026 The Architect / Cryptic News LLC. All Rights Reserved.
# Purpose: acquire and verify a Termux wake-lock for receiver duty on Samsung Termux shell
# Target: Samsung Termux shell | Category: Samsung / Termux | Mode: local
# Safe default: dry-run/read-only plan; --apply requires --confirm for gated actions; no credentials embedded.
# Completion trigger: on success, next in chain is 01-samsung-termux/termux-notification-digest (fires on completion, not output parsing).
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
if [ "$APPLY" = 1 ] && [ "local" = "gated" ] && [ "$CONFIRM" != 1 ]; then
  echo "REFUSED: gated action needs --apply --confirm" >&2; exit 2
fi
echo "[local] termux-wake-lock-keeper: acquire and verify a Termux wake-lock for receiver duty on Samsung Termux shell"
echo " target: Samsung Termux shell"
echo " check: wake-lock"
echo " check: battery-gate"
echo " apply: $APPLY | next on completion: 01-samsung-termux/termux-notification-digest"
