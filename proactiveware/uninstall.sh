#!/bin/bash
# Remove Nexus ProactiveWare from this device
launchctl unload ~/Library/LaunchAgents/com.nexus.proactiveware.plist 2>/dev/null || true
rm -f ~/Library/LaunchAgents/com.nexus.proactiveware.plist
systemctl --user disable --now nexus-proactiveware 2>/dev/null || true
rm -f ~/.config/systemd/user/nexus-proactiveware.service ~/.termux/boot/02-nexus-proactiveware
pkill -f "nexus-proactiveware/core/agent.py" 2>/dev/null || true
pkill -f "nexus-proactiveware/core/hub.py" 2>/dev/null || true
echo "Removed. Delete the project folder to finish."
