#!/bin/bash
set -u; DIR="$(cd "$(dirname "$0")/../.." && pwd)"
mkdir -p ~/Library/LaunchAgents "$DIR/data"
cat > ~/Library/LaunchAgents/com.nexus.proactiveware.plist <<EOS
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>Label</key><string>com.nexus.proactiveware</string>
<key>ProgramArguments</key><array><string>/usr/bin/python3</string><string>$DIR/core/agent.py</string></array>
<key>EnvironmentVariables</key><dict><key>NEXUS_DEVICE</key><string>macbook</string></dict>
<key>RunAtLoad</key><true/><key>KeepAlive</key><true/>
<key>StandardOutPath</key><string>$DIR/data/agent.log</string>
<key>StandardErrorPath</key><string>$DIR/data/agent.log</string>
</dict></plist>
EOS
launchctl unload ~/Library/LaunchAgents/com.nexus.proactiveware.plist 2>/dev/null || true
launchctl load ~/Library/LaunchAgents/com.nexus.proactiveware.plist
echo "macbook agent persistent via launchd (KeepAlive). Log: $DIR/data/agent.log"
