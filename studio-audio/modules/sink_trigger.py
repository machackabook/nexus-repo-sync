# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Backend CLI function sink trigger: nexus-audio sink <id> on|off|volume <0-1>"""
import sys, json
def trigger(sink, action, value=None):
    if action not in ("on","off","volume","mute","unmute"): return {"ok":False,"error":"bad action"}
    return {"ok":True,"sink":sink,"action":action,"value":value,"via":"studio-launch-point"}
if __name__=="__main__":
    a=sys.argv[1:]; print(json.dumps(trigger(a[0],a[1],a[2] if len(a)>2 else None)))
