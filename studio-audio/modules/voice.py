# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Siri replacement: transcript -> intent -> action (ChromeVox/xjterm friendly)."""
import re
def parse(text):
    t=text.lower()
    m=re.search(r"(play|route|send) (.+?) (?:to|on) (.+)",t)
    if m: return {"intent":"route","source":m.group(2).strip(),"sink":m.group(3).strip()}
    if "volume" in t: return {"intent":"volume","value":re.search(r"(\d+)",t).group(1) if re.search(r"\d+",t) else None}
    if "snapshot" in t or "backup" in t: return {"intent":"snapshot"}
    return {"intent":"unknown","text":text}
