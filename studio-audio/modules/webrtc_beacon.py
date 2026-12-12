# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""WebRTC beacon/telecom config for own nodes. Signaling via studio_api;
media peer-to-peer. STUN public, TURN = own server (coturn) with credentials
from env. Loopback knock: token header, bind 127.0.0.1/tailnet only."""
import os
def ice_config():
    turn=os.environ.get("NEXUS_TURN_URL","")
    servers=[{"urls":"stun:stun.l.google.com:19302"}]
    if turn: servers.append({"urls":turn,"username":os.environ.get("NEXUS_TURN_USER",""),"credential":os.environ.get("NEXUS_TURN_PASS","")})
    return {"iceServers":servers,"signaling":"/api/audio/webrtc/signal","knock":"X-Nexus-Token header, loopback/tailnet bind only"}
