# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Nexus node as satellite instance: register, heartbeat, speaker config."""
import json, platform, socket, time
def node_card(name=None, speakers=None):
    return {"id": name or socket.gethostname(), "kind":"satellite-instance",
      "os": platform.system(), "speakers": speakers or [{"name":"default","enabled":True,"volume":0.8,"delay_ms":0}],
      "protocols":["airplay","raop","http-share","webrtc"], "heartbeat": int(time.time())}
if __name__=="__main__": print(json.dumps(node_card(),indent=1))
