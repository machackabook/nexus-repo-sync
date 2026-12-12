# Function map — every function, as our modules (no app binaries used)
Studio is the launch point. Nexus nodes register as satellite instances.
## Airfoil Satellite / Speakers -> satellite_node.py
AirPlay/RAOP receive, speaker naming, volume, source display, reconnect,
login-item persistence, per-speaker enable/disable -> node registry + heartbeat.
## Airfoil (controller) -> singular_audio.py route planner
Source select, multi-speaker fan-out, sync delay, speaker groups.
## Airfoil Video Player -> stream_server.py video endpoint slot
AirPlay video receive, fullscreen display, audio follows video.
## Audio Hijack -> hijack_graph.py
App/input capture, session graph blocks (source, gain, EQ slot, recorder,
broadcast, output), schedule start/stop, record WAV, stream out.
## Automator 2.10 -> workflow_pipeline.py (AI-triggered, not Shortcuts)
Actions chain, variables, conditionals, folder triggers, calendar triggers,
run-shell/AppleScript slots -> completion-triggered pipeline steps.
## Mission Control 1.2 -> spaces.py
Spaces/desktops, window overview -> node spaces (home, studio, tv, mobile),
4x2 pixel cluster grid, one glance status.
## Siri 1.0 -> voice.py
Voice command parse -> intent -> sink trigger / route / workflow. Transcript in,
action out; works with ChromeVox/screen-reader text and xjterm overlay.
## Time Machine 1.3 -> snapshot.py
Versioned snapshots, incremental copy, restore point, retention -> Merkle
snapshot of audio config/catalog, restore any node config.
## Nexus synth + Audio Max x5 Singularity -> synth.py + studio panel
Tone/spatial render, 5-lane mixer (x5), singularity dashboard panel.
## Telecom/beacon -> webrtc_beacon.py
WebRTC signaling (own nodes), STUN/TURN config, loopback knock entry
(token-gated, 127.0.0.1/tailnet only), Owncast-style stream page.
Ham/UHF/FM: receive/catalog/design only until licensed operator + radio;
no transmitting from software alone. MMS/RCS: carrier functions, not ours;
node messaging rides WebRTC/datachannel + webhook.
## Packages -> package.py
Transparent signed polyglot package (zip + manifest + Merkle), audio
watermark provenance for our own media. No covert/trojan behavior.
## Domino cascade -> domino.py
Single-source manifest; nodes pull, verify Merkle, apply, report; 4x2 grid.
