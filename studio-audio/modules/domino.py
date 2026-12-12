# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Domino cascade: single-source manifest, nodes pull+verify+apply+report."""
import hashlib, json
def manifest(version, modules):
    body=json.dumps({"version":version,"modules":modules},sort_keys=True)
    return {"version":version,"modules":modules,"merkle":hashlib.sha256(body.encode()).hexdigest()}
def apply(node, man):
    body=json.dumps({"version":man["version"],"modules":man["modules"]},sort_keys=True)
    ok=hashlib.sha256(body.encode()).hexdigest()==man["merkle"]
    return {"node":node,"applied":ok,"version":man["version"]}
