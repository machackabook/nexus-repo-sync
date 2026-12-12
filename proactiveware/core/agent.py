# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Nexus ProactiveWare sensor agent — runs forever, never exits on its own.
Watches: listening ports opening/closing, new connection attempts,
streaming-port activity, LAN device joins. Alerts -> data/alerts.jsonl + hub POST.
Defensive only: observes own device/network, no scanning of strangers beyond
the home LAN sweep the owner configured, no exploitation, visible service."""
import json, os, platform, socket, subprocess, sys, time, urllib.request
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data"); os.makedirs(DATA, exist_ok=True)
CONFIG = {}
cfg_path = os.path.join(ROOT, "config", "cluster.json")
if os.path.exists(cfg_path):
    CONFIG = json.load(open(cfg_path))
DEVICE = os.environ.get("NEXUS_DEVICE") or CONFIG.get("device_name") or socket.gethostname()
HUB = os.environ.get("NEXUS_HUB") or CONFIG.get("hub_url", "")
TOKEN = os.environ.get("NEXUS_TOKEN") or CONFIG.get("token", "")
INTERVAL = int(os.environ.get("NEXUS_INTERVAL") or CONFIG.get("interval_seconds", 15))

STREAMING_PORTS = {554:"RTSP",1935:"RTMP",8008:"Cast",8009:"Cast",8060:"Roku-ECP",
 32400:"Plex",8096:"Jellyfin",7000:"AirPlay",5000:"AirPlay",8554:"RTSP-alt",
 3478:"STUN/WebRTC",5349:"TURNS",8888:"stream-http",49152:"UPnP",1900:"SSDP",
 5353:"mDNS",3689:"DAAP",6600:"MPD",17500:"Dropbox-LAN",62078:"iPhone-sync"}

def now(): return datetime.now(timezone.utc).isoformat()
def run(cmd):
    try: return subprocess.run(cmd, capture_output=True, text=True, timeout=10).stdout
    except Exception: return ""

def listening_ports():
    ports = set()
    out = run(["ss","-tuln"]) or run(["netstat","-tuln"]) or run(["netstat","-an"])
    for line in out.splitlines():
        for tok in line.split():
            if ":" in tok and tok.rsplit(":",1)[-1].isdigit():
                if "LISTEN" in line or "udp" in line.lower() or "UNCONN" in line:
                    ports.add(int(tok.rsplit(":",1)[-1]))
    if platform.system() == "Darwin" or not ports:
        out = run(["lsof","-nP","-iTCP","-sTCP:LISTEN"])
        for line in out.splitlines()[1:]:
            for tok in line.split():
                if ":" in tok and tok.rsplit(":",1)[-1].isdigit():
                    ports.add(int(tok.rsplit(":",1)[-1]))
    return ports

def connections():
    conns = set()
    out = run(["ss","-tun","state","established"]) or run(["netstat","-tn"]) or run(["netstat","-an"])
    for line in out.splitlines():
        parts = line.split()
        addrs = [p for p in parts if ":" in p and p.rsplit(":",1)[-1].isdigit()]
        if len(addrs) >= 2 and ("ESTAB" in line or "ESTABLISHED" in line):
            conns.add((addrs[-2], addrs[-1]))
    return conns

def lan_devices():
    """Ping-sweep configured LAN /24 (owner network) + ARP table read."""
    seen = set()
    out = run(["arp","-a"]) + run(["ip","neigh"])
    for line in out.splitlines():
        for tok in line.replace("("," ").replace(")"," ").split():
            parts = tok.split(".")
            if len(parts)==4 and all(p.isdigit() for p in parts):
                seen.add(tok)
    return seen

def alert(kind, detail):
    rec = {"ts": now(), "device": DEVICE, "kind": kind, "detail": detail}
    with open(os.path.join(DATA,"alerts.jsonl"),"a") as f:
        f.write(json.dumps(rec)+"\n")
    print(f"[{rec['ts']}] {DEVICE} {kind}: {detail}", flush=True)
    if HUB:
        try:
            req = urllib.request.Request(HUB.rstrip("/")+"/api/alert",
                data=json.dumps(rec).encode(),
                headers={"Content-Type":"application/json","X-Nexus-Token":TOKEN})
            urllib.request.urlopen(req, timeout=5)
        except Exception as e:
            print(f"hub post failed (will keep logging locally): {e}", flush=True)

def heartbeat(state):
    if not HUB: return
    try:
        req = urllib.request.Request(HUB.rstrip("/")+"/api/heartbeat",
            data=json.dumps({"device":DEVICE,"ts":now(),"state":state}).encode(),
            headers={"Content-Type":"application/json","X-Nexus-Token":TOKEN})
        urllib.request.urlopen(req, timeout=5)
    except Exception:
        pass

def main():
    alert("agent-start", f"{platform.system()} {platform.machine()} interval={INTERVAL}s hub={HUB or 'local-only'}")
    prev_ports = listening_ports(); prev_conns = connections(); prev_lan = lan_devices()
    alert("baseline", f"listening={sorted(prev_ports)} conns={len(prev_conns)} lan={sorted(prev_lan)}")
    while True:  # proactiveware: does not end when the installer ends
        try:
            time.sleep(INTERVAL)
            ports, conns, lan = listening_ports(), connections(), lan_devices()
            for p in sorted(ports - prev_ports):
                kind = "streaming-port-open" if p in STREAMING_PORTS else "port-open"
                alert(kind, f"port {p} {STREAMING_PORTS.get(p,'')}".strip())
            for p in sorted(prev_ports - ports):
                alert("port-close", f"port {p}")
            for local, remote in sorted(conns - prev_conns):
                rport = int(remote.rsplit(":",1)[-1]) if remote.rsplit(":",1)[-1].isdigit() else 0
                kind = "streaming-connection" if rport in STREAMING_PORTS else "connection-attempt"
                alert(kind, f"{local} -> {remote} {STREAMING_PORTS.get(rport,'')}".strip())
            for ip in sorted(lan - prev_lan):
                alert("lan-device-join", ip)
            prev_ports, prev_conns, prev_lan = ports, conns, lan
            heartbeat({"listening":sorted(ports),"connections":len(conns),"lan":sorted(lan)})
        except KeyboardInterrupt:
            alert("agent-stop","keyboard interrupt"); return
        except Exception as e:
            alert("agent-error", repr(e)); time.sleep(5)

if __name__ == "__main__":
    main()
