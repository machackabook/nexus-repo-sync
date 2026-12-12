# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Mission Control spaces for nodes + 4x2 pixel cluster grid."""
SPACES=["home","studio","tv","mobile"]
def grid(nodes):
    cells=(nodes+[None]*8)[:8]
    return [cells[i*4:(i+1)*4] for i in range(2)]
