# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Audio Hijack session graph as data: blocks wired source->...->outputs."""
BLOCKS=["app-source","input-source","gain","eq","recorder","broadcast","airplay-out","mesh-share-out"]
def session(name, source, outputs):
    return {"name":name,"blocks":[{"type":"app-source","app":source},{"type":"gain","db":0},
      {"type":"recorder","format":"wav"}]+[{"type":o} for o in outputs],"schedule":None}
