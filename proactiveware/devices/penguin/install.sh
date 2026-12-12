#!/bin/bash
set -u; DIR="$(cd "$(dirname "$0")/../.." && pwd)"; mkdir -p "$DIR/data" ~/.config/systemd/user
cat > ~/.config/systemd/user/nexus-proactiveware.service <<EOS
[Unit]
Description=Nexus ProactiveWare sensor
After=network.target
[Service]
Environment=NEXUS_DEVICE=penguin
ExecStart=/usr/bin/python3 $DIR/core/agent.py
Restart=always
RestartSec=5
[Install]
WantedBy=default.target
EOS
if systemctl --user daemon-reload 2>/dev/null && systemctl --user enable --now nexus-proactiveware 2>/dev/null; then
  echo "penguin agent persistent via systemd user service"
else
  nohup env NEXUS_DEVICE=penguin python3 "$DIR/core/agent.py" >>"$DIR/data/agent.log" 2>&1 &
  echo "penguin agent running via nohup pid $! (systemd user unavailable in this container)"
fi
