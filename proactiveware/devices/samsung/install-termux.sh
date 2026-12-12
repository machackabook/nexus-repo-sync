#!/data/data/com.termux/files/usr/bin/bash
set -u; DIR="$(cd "$(dirname "$0")/../.." && pwd)"; mkdir -p "$DIR/data" ~/.termux/boot
cat > ~/.termux/boot/02-nexus-proactiveware <<EOS
#!/data/data/com.termux/files/usr/bin/bash
termux-wake-lock
NEXUS_DEVICE=samsung nohup python3 $DIR/core/agent.py >>$DIR/data/agent.log 2>&1 &
NEXUS_DEVICE=samsung nohup python3 $DIR/core/hub.py >>$DIR/data/hub.log 2>&1 &
EOS
chmod +x ~/.termux/boot/02-nexus-proactiveware
termux-wake-lock 2>/dev/null || true
NEXUS_DEVICE=samsung nohup python3 "$DIR/core/agent.py" >>"$DIR/data/agent.log" 2>&1 &
NEXUS_DEVICE=samsung nohup python3 "$DIR/core/hub.py" >>"$DIR/data/hub.log" 2>&1 &
echo "samsung agent+hub running, Termux:Boot hook installed (persistent across reboot)"
