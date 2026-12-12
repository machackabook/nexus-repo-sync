# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Linked triggered command structures: run by id, completion events chain."""
import json, os
TROVE=json.load(open(os.path.join(os.path.dirname(__file__),"trove.json")))
def run(structure_id, executor=None):
    s=next((x for x in TROVE["structures"] if x["id"]==structure_id),None)
    if not s: return {"ok":False,"error":"unknown structure"}
    events=[]
    for step in s["steps"]:
        if executor: executor(step)
        events.append(step+".completed")
    return {"ok":True,"structure":structure_id,"trigger":s["trigger"],"events":events}
def list_structures(): return [s["id"] for s in TROVE["structures"]]
