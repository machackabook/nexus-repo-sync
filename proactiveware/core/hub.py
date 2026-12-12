# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Nexus Hub — API + remote-desktop-style console for the cluster.
Serves the Nexus Studio dashboard, aggregates alerts/heartbeats from every
node, queues allowlisted commands (snapshot/verify/ping/restart-agent).
Token auth via X-Nexus-Token. Bind LAN/tailnet only, never public internet."""
import json, os, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data"); os.makedirs(DATA, exist_ok=True)
CONFIG = {}
p = os.path.join(ROOT, "config", "cluster.json")
if os.path.exists(p): CONFIG = json.load(open(p))
TOKEN = os.environ.get("NEXUS_TOKEN") or CONFIG.get("token", "")
PORT = int(os.environ.get("NEXUS_HUB_PORT") or CONFIG.get("hub_port", 8891))
DEVICES, ALERTS, COMMANDS = {}, [], []
ALLOWED_COMMANDS = {"snapshot", "verify", "ping", "restart-agent"}

DASH = """<!doctype html><html><head><meta charset=utf-8>
<title>Nexus Studio — ProactiveWare Console</title>
<style>body{font-family:system-ui;background:#0b0f14;color:#dbe7f3;margin:2rem}
.card{background:#131a22;border:1px solid #243140;border-radius:12px;padding:1rem;margin:1rem 0}
code{color:#7ee0a3}h1{font-size:1.3rem}</style></head><body>
<h1>Nexus Studio — Device Environment Sensor Console</h1>
<div class=card><b>Devices</b><pre id=devices>loading</pre></div>
<div class=card><b>Alerts</b> (port-open / streaming / connection / LAN join)<pre id=alerts>loading</pre></div>
<script>
async function tick(){
 for (const [id,url] of [['devices','/api/devices'],['alerts','/api/alerts']]) {
  try{ const r=await fetch(url); document.getElementById(id).textContent=
    JSON.stringify(await r.json(),null,2);}catch(e){document.getElementById(id).textContent=e;}
 }}
tick(); setInterval(tick,5000);
</script></body></html>"""

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _json(self, obj, code=200):
        body = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(body))); self.end_headers()
        self.wfile.write(body)
    def _auth(self):
        return not TOKEN or self.headers.get("X-Nexus-Token") == TOKEN
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            body = DASH.encode()
            self.send_response(200); self.send_header("Content-Type","text/html")
            self.send_header("Content-Length",str(len(body))); self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/devices": self._json(DEVICES)
        elif self.path == "/api/alerts": self._json(ALERTS[-200:])
        elif self.path == "/api/health": self._json({"ok":True,"devices":len(DEVICES),"alerts":len(ALERTS)})
        elif self.path.startswith("/api/commands/"):
            dev = self.path.rsplit("/",1)[-1]
            mine = [c for c in COMMANDS if c["device"]==dev and not c["done"]]
            for c in mine: c["done"]=True
            self._json(mine)
        else: self._json({"error":"not found"},404)
    def do_POST(self):
        if not self._auth(): return self._json({"error":"bad token"},401)
        try: data = json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
        except Exception: return self._json({"error":"bad json"},400)
        if self.path == "/api/alert":
            ALERTS.append(data)
            with open(os.path.join(DATA,"hub-alerts.jsonl"),"a") as f: f.write(json.dumps(data)+"\n")
            print(f"ALERT {data.get('device')} {data.get('kind')}: {data.get('detail')}", flush=True)
            self._json({"ok":True})
        elif self.path == "/api/heartbeat":
            DEVICES[data.get("device","?")] = {"ts":data.get("ts"),"state":data.get("state")}
            self._json({"ok":True})
        elif self.path == "/api/command":
            if data.get("command") not in ALLOWED_COMMANDS:
                return self._json({"error":f"command not allowlisted: {sorted(ALLOWED_COMMANDS)}"},400)
            COMMANDS.append({"device":data.get("device"),"command":data["command"],
                             "ts":datetime.now(timezone.utc).isoformat(),"done":False})
            self._json({"ok":True,"queued":COMMANDS[-1]})
        else: self._json({"error":"not found"},404)

if __name__ == "__main__":
    print(f"Nexus Hub on 0.0.0.0:{PORT} (LAN/tailnet only) token={'set' if TOKEN else 'UNSET - set NEXUS_TOKEN'}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), H).serve_forever()
