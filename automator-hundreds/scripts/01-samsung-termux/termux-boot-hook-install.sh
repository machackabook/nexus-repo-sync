#!/usr/bin/env bash
# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / SERIES: The Nexus of Gaia / ID: 137451921129154222|040592|433855274 / © 2026 The Architect / Cryptic News LLC. All Rights Reserved.
# Purpose: install the nexus receiver boot hook (wake-lock, sshd, mesh-audio) on Samsung Termux shell
# Target: Samsung Termux shell | Category: Samsung / Termux | Mode: gated
# Safe default: dry-run/read-only plan; --apply requires --confirm for gated actions; no credentials embedded.
# Completion trigger: on success, next in chain is 01-samsung-termux/termux-sshd-keyonly-check (fires on completion, not output parsing).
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
if [ "$APPLY" = 1 ] && [ "gated" = "gated" ] && [ "$CONFIRM" != 1 ]; then
  echo "REFUSED: gated action needs --apply --confirm" >&2; exit 2
fi
echo "[gated] termux-boot-hook-install: install the nexus receiver boot hook (wake-lock, sshd, mesh-audio) on Samsung Termux shell"
echo " target: Samsung Termux shell"
echo " check: boot-dir"
echo " check: existing-hooks"
echo " check: backup"
echo " apply: $APPLY | next on completion: 01-samsung-termux/termux-sshd-keyonly-check"
