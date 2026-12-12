# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Time Machine replacement: Merkle snapshot + restore manifest."""
import hashlib, json, os, time
def snap(paths):
    items=[]
    for p in paths:
        if os.path.isfile(p): items.append({"path":p,"sha256":hashlib.sha256(open(p,"rb").read()).hexdigest()})
    root=hashlib.sha256("".join(i["sha256"] for i in items).encode()).hexdigest()
    return {"created":int(time.time()),"merkle":root,"items":items}
