# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Omniwrapp: one endpoint wrapper over studio_api. Brokers calls with
per-provider OAuth kept separate; never collects or merges tokens.
Biometrics/proximity stay on-device (platform unlock), server sees result."""
def wrap(route, payload=None): return {"route":route,"payload":payload or {},"auth":"X-Nexus-Token + platform unlock on device"}
