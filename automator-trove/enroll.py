# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""New device seamless enroll: catalog -> classify -> satellite -> 4x2 grid.
Broken/headless devices get node roles: compute, storage, stream, beacon."""
ROLES=["satellite-speaker","camera-ptz","compute","storage","stream-beacon","display-webtvos","sensor"]
def enroll(name, kind): return {"name":name,"kind":kind,"role":kind if kind in ROLES else "sensor","state":"cataloged, awaiting owner confirm"}
