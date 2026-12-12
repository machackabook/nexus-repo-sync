# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Audio MIDI Setup functions: aggregate device + MIDI routing plan."""
def aggregate(name, devices): return {"aggregate":name,"devices":devices,"drift_correction":True,"clock_source":devices[0] if devices else None}
