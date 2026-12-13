#!/usr/bin/env fish
# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / SERIES: The Nexus of Gaia / ID: 137451921129154222|040592|433855274 / © 2026 The Architect / Cryptic News LLC. All Rights Reserved.
# Purpose: print red/black dynamic header banner for the tree on Azazel GodMode Architect profile
# Target: Azazel GodMode Architect profile | Category: Profiles: Azazel / Gaia / Lilith / Nexus (AZAZEL! fish entry) | Mode: local
# Safe default: dry-run/read-only plan; --apply requires --confirm for gated actions; no credentials embedded.
# Completion trigger: on success, next in chain is 16-profiles-azazel-gaia/azazel-profile-persona-check (fires on completion, not output parsing).
set apply 0
set confirm 0
for arg in $argv
    switch $arg
        case --apply
            set apply 1
        case --confirm
            set confirm 1
        case --help -h
            echo "Usage: azazel-profile-header-banner [--apply] [--confirm]"
            exit 0
        case '*'
            echo "unknown arg: $arg" >&2
            exit 2
    end
end
if test $apply -eq 1; and test "local" = gated; and test $confirm -ne 1
    echo "REFUSED: gated action needs --apply --confirm" >&2
    exit 2
end
echo "[local] azazel-profile-header-banner: print red/black dynamic header banner for the tree on Azazel GodMode Architect profile"
echo " target: Azazel GodMode Architect profile"
echo " check: banner"
echo " check: counts"
echo " check: categories"
echo " apply: $apply | next on completion: 16-profiles-azazel-gaia/azazel-profile-persona-check"
