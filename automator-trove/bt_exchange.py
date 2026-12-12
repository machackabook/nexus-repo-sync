# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Bluetooth File Exchange functions: OBEX send/receive queue."""
def queue_send(device, files): return {"device":device,"files":files,"protocol":"obex-opp","state":"queued"}
