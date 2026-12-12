#!/bin/bash
# Nexus ProactiveWare bootstrap — any device with the project documents
# clones/pulls the single repository, verifies Merkle integrity, self-heals,
# installs the sensor for this device, and leaves it running (does not end).
set -u
REPO="${NEXUS_REPO:-https://github.com/machackabook/nexus-repo-sync.git}"
DIR="${NEXUS_DIR:-$HOME/nexus-proactiveware}"
if [ -d "$DIR/.git" ]; then git -C "$DIR" pull --ff-only || true
elif [ -f "$DIR/core/agent.py" ]; then echo "Using local project copy at $DIR"
else git clone "$REPO" "$DIR"; fi
cd "$DIR" || exit 1
# Single repo layout: project lives under proactiveware/
[ -f proactiveware/core/agent.py ] && cd proactiveware
python3 core/verify.py || { echo "verify failed, healing attempted above"; python3 core/verify.py; }
case "$(uname -s)" in
  Darwin) bash devices/macbook/install.sh ;;
  Linux)
    if [ -d /data/data/com.termux ]; then bash devices/samsung/install-termux.sh
    else bash devices/penguin/install.sh; fi ;;
  *) echo "Unknown OS: run the matching devices/*/install script manually" ;;
esac
echo "Bootstrap complete. Agent is persistent; it does not end with this script."
