# Copyright: The Architect / Nexus / Cryptic News LLC / ID: 137451921129154222|040592|433855274
"""Nexus Studio HTTPS API aggregator — plugins, ADB, xjterm, cloud-sync, hub proxy."""
import json, os, ssl, subprocess, sys, urllib.request, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "adb"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "xjterm"))
from adb_bridge import adb_command
from xjterm import XJTerm

TOKEN = os.environ.get("NEXUS_TOKEN", "")
HUB = os.environ.get("NEXUS_HUB", "http://192.168.1.228:8891")
PORT = int(os.environ.get("STUDIO_API_PORT", "8443"))
PLUGINS = [
 {"id":"adb-edge-bridge","name":"ADB Edge Bridge","routes":["/api/adb/connect","/api/adb/shell","/api/adb/push","/api/adb/pull"]},
 {"id":"xjterm","name":"xjterm IDE Terminal","routes":["/api/xjterm/session","/api/xjterm/send","/api/xjterm/poll"]},
 {"id":"cloud-sync","name":"Cloud Sync Adapter","routes":["/api/cloud-sync/status","/api/cloud-sync/pull"]},
 {"id":"singular-audio","name":"Singular Audio System","routes":["/api/audio/endpoints","/api/audio/route","/api/audio/launch","/api/audio/nodes","/api/audio/sink-trigger","/api/audio/voice"]},
 {"id":"automator-trove","name":"Automator Trove Launch Point","routes":["/api/automator/structures","/api/automator/run"]},
 {"id":"proactiveware","name":"ProactiveWare Sensor Console","routes":["/api/devices","/api/alerts"]},
]
term = XJTerm()

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _json(self, obj, code=200):
        b = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type","application/json")
        self.send_header("Access-Control-Allow-Origin","*")
        self.send_header("Access-Control-Allow-Headers","Content-Type,X-Nexus-Token")
        self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_OPTIONS(self): self._json({"ok":True})
    def _auth(self): return not TOKEN or self.headers.get("X-Nexus-Token") == TOKEN
    def _body(self):
        try: return json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
        except Exception: return {}
    def do_GET(self):
        if self.path == "/api/health": return self._json({"ok":True,"service":"nexus-studio-api","plugins":[p["id"] for p in PLUGINS]})
        if self.path == "/api/plugins": return self._json(PLUGINS)
        if self.path == "/api/audio/endpoints":
            import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__),"..","audio"))
            import singular_audio; return self._json(singular_audio.endpoints())
        if self.path in ("/api/devices","/api/alerts"):
            try:
                with urllib.request.urlopen(HUB+self.path, timeout=5) as r:
                    return self._json(json.loads(r.read()))
            except Exception as e: return self._json({"error":f"hub unreachable: {e}"},502)
        if self.path.startswith("/api/xjterm/poll"):
            sid = self.path.split("session=")[-1]
            return self._json(term.poll(sid))
        self._json({"error":"not found"},404)
    def do_POST(self):
        if not self._auth(): return self._json({"error":"bad token"},401)
        data = self._body()
        if self.path.startswith("/api/adb/"):
            return self._json(adb_command(self.path.rsplit("/",1)[-1], data))
        if self.path == "/api/xjterm/session": return self._json({"session":term.create(data.get("device","local"))})
        if self.path == "/api/xjterm/send": return self._json(term.send(data.get("session",""), data.get("command","")))
        if self.path == "/api/audio/route":
            import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__),"..","audio"))
            import singular_audio; return self._json(singular_audio.plan_route(data.get("source",""), data.get("sink","")))
        if self.path in ("/api/audio/launch","/api/audio/nodes"):
            import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__),"..","audio")); sys.path.insert(0, os.path.join(os.path.dirname(__file__),"..","audio","modules"))
            import singular_audio, satellite_node, spaces
            eps=singular_audio.endpoints(live=False)["endpoints"]
            return self._json({"launch_point":"nexus-studio","nodes":eps,"spaces":spaces.SPACES,"grid_4x2":spaces.grid([e["id"] for e in eps]),"satellite_template":satellite_node.node_card()})
        if self.path == "/api/audio/sink-trigger":
            import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__),"..","audio","modules"))
            import sink_trigger; return self._json(sink_trigger.trigger(data.get("sink",""),data.get("action",""),data.get("value")))
        if self.path == "/api/audio/voice":
            import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__),"..","audio","modules"))
            import voice; return self._json(voice.parse(data.get("text","")))
        if self.path == "/api/automator/structures":
            import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__),"..","automator"))
            import trove; return self._json({"structures":trove.list_structures()})
        if self.path == "/api/automator/run":
            import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__),"..","automator"))
            import trove; return self._json(trove.run(data.get("structure","")))
        if self.path == "/api/cloud-sync/status":
            return self._json({"github":"machackabook+Azazeleous linked","drive":"connected","mode":"copy-only, merkle-verified"})
        self._json({"error":"not found"},404)

if __name__ == "__main__":
    srv = ThreadingHTTPServer(("0.0.0.0", PORT), H)
    cert, key = os.environ.get("STUDIO_CERT",""), os.environ.get("STUDIO_KEY","")
    if cert and key:
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); ctx.load_cert_chain(cert, key)
        srv.socket = ctx.wrap_socket(srv.socket, server_side=True)
        print(f"Nexus Studio API HTTPS on :{PORT}", flush=True)
    else:
        print(f"Nexus Studio API HTTP on :{PORT} (put stagehand HTTPS in front: Tailscale Funnel / Cloudflare Tunnel / Caddy)", flush=True)
    srv.serve_forever()
