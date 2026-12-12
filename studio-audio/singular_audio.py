# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Singular Audio System — one endpoint registry + route planner for Nexus Studio.

Merges: Rogue Amoeba Airfoil Satellite / Speakers / Video Player / Audio Hijack
(user-supplied, deprecated, no provider updates), Samsung mesh-audio share,
Echo Dot/Alexa, Fire TV, Roku, gaiaswindow Airfoil, Chromebook.
Discovery: mDNS (_airplay._tcp, _raop._tcp) where dns-sd/avahi exists, plus
TCP probes of known mesh endpoints. Planning only — playback stays native
on each device (AirPlay, Bluetooth A2DP, HTTP share, Alexa voice/app)."""
import json, shutil, socket, subprocess

ENDPOINTS = [
 {"id":"macbook-satellite","name":"MacBook Airfoil Satellite 5.12.6","kind":"sink","os":"macos","protocols":["airplay","raop"],"host":None,"port":5000},
 {"id":"macbook-hijack","name":"MacBook Audio Hijack 3.5.7","kind":"source+processor","os":"macos","protocols":["coreaudio","airplay-out","record","broadcast","bluetooth-a2dp"],"host":None,"port":None},
 {"id":"macbook-video","name":"MacBook Airfoil Video Player 4.9.2","kind":"sink","os":"macos","protocols":["airplay-video"],"host":None,"port":7000},
 {"id":"gaiaswindow-airfoil","name":"gaiaswindow Airfoil (DESKTOP-BUSPL7M speaker seen)","kind":"source+controller","os":"windows","protocols":["airplay-out"],"host":"192.168.1.230","port":None},
 {"id":"samsung-mesh","name":"Samsung audio receiver + mesh share","kind":"receiver+source","hub_role":"primary-receiver","os":"android","protocols":["http-share","bluetooth-a2dp"],"host":"192.168.1.228","port":8891},
 {"id":"echo-dot","name":"Echo Dot-UMM / Alexa","kind":"sink+voice","os":"alexa","protocols":["bluetooth-a2dp","alexa-voice","alexa-app"],"host":None,"port":None},
 {"id":"firetv","name":"Toshiba Fire TV audio receiver","kind":"receiver","hub_role":"primary-receiver","os":"fireos","protocols":["alexa-linked","adb","http"],"host":"192.168.1.64","port":5555},
 {"id":"roku-hisense","name":"Hisense Roku Bedroom","kind":"sink","os":"roku","protocols":["ecp","airplay"],"host":"192.168.1.251","port":8060},
 {"id":"roku-stick","name":"Roku 4K Stick","kind":"sink","os":"roku","protocols":["ecp"],"host":"192.168.1.232","port":8060},
 {"id":"chromebook","name":"Chromebook penguin","kind":"source+sink","os":"chromeos","protocols":["pipewire","http-share"],"host":"192.168.1.85","port":None},
]
HUB_RECEIVERS = ["samsung-mesh", "firetv"]  # user direction 2026-12-12
BRIDGES = [  # (from_protocol, to_protocol, via, note)
 ("http-share","http","samsung-mesh","Samsung receiver hands the hub stream to the Toshiba Fire TV receiver"),
 ("airplay-out","http-share","gaiaswindow-airfoil","Hub converts Airfoil/Hijack output to the Samsung receiver share"),
 ("airplay-out","http","samsung-mesh","Airfoil/Hijack source enters Samsung receiver; Samsung/Alexa leg wakes Fire TV receiver"),
 ("http-share","bluetooth-a2dp","samsung-mesh","Samsung plays share out to Echo Dot bond"),
 ("coreaudio","airplay-out","macbook-hijack","Hijack session -> Airfoil -> Satellite/Echo-class receivers"),
 ("airplay-out","airplay","gaiaswindow-airfoil","gaiaswindow Airfoil -> MacBook Satellite / Roku AirPlay"),
 ("alexa-voice","alexa-linked","echo-dot","Alexa voice controls Fire TV; no Alexa API exists, app+voice leg only"),
]

def probe(host, port, timeout=1.5):
    if not host or not port: return None
    try:
        with socket.create_connection((host, port), timeout=timeout): return True
    except OSError: return False

def discover_mdns():
    out = []
    if shutil.which("dns-sd"):
        for svc in ("_airplay._tcp", "_raop._tcp"):
            try:
                r = subprocess.run(["dns-sd","-B",svc,"local."], capture_output=True, text=True, timeout=3)
                out += [l.strip() for l in r.stdout.splitlines() if "Add" in l]
            except Exception: pass
    elif shutil.which("avahi-browse"):
        try:
            r = subprocess.run(["avahi-browse","-rt","_airplay._tcp"], capture_output=True, text=True, timeout=5)
            out += [l.strip() for l in r.stdout.splitlines() if l.startswith("=")]
        except Exception: pass
    return out

def endpoints(live=True):
    eps = [dict(e) for e in ENDPOINTS]
    if live:
        for e in eps: e["reachable"] = probe(e["host"], e["port"])
    return {"hub_receivers": HUB_RECEIVERS, "endpoints": eps, "mdns_airplay": discover_mdns() if live else []}

def plan_route(source_id, sink_id):
    src = next((e for e in ENDPOINTS if e["id"]==source_id), None)
    snk = next((e for e in ENDPOINTS if e["id"]==sink_id), None)
    if not src or not snk: return {"ok":False,"error":"unknown endpoint"}
    shared = set(src["protocols"]) & set(snk["protocols"])
    if shared: return {"ok":True,"hops":[source_id,sink_id],"via":sorted(shared)[0]}
    for fp,tp,via,note in BRIDGES:
        if fp in src["protocols"] and tp in snk["protocols"]:
            hops = [source_id,sink_id] if via == source_id else [source_id,via,sink_id]
            return {"ok":True,"hops":hops,"via":f"{fp}->{tp}","note":note}
    return {"ok":False,"error":"no native path; add a bridge node (Samsung BT or Mac Hijack/Airfoil)","source":src["protocols"],"sink":snk["protocols"]}

if __name__ == "__main__":
    print(json.dumps(endpoints(live=False), indent=1))
    print(plan_route("gaiaswindow-airfoil","macbook-satellite"))
    print(plan_route("gaiaswindow-airfoil","samsung-mesh"))
    print(plan_route("gaiaswindow-airfoil","firetv"))
    print(plan_route("samsung-mesh","firetv"))
    print(plan_route("samsung-mesh","echo-dot"))
