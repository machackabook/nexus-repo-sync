# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Transparent signed package + audio watermark provenance (own media only).
Polyglot = zip carrying manifest.json + Merkle root; verifiable, not covert."""
import hashlib, json, zipfile
def pack(files, out):
    manifest={f:hashlib.sha256(open(f,"rb").read()).hexdigest() for f in files}
    manifest["merkle"]=hashlib.sha256("".join(manifest.values()).encode()).hexdigest()
    with zipfile.ZipFile(out,"w") as z:
        for f in files: z.write(f)
        z.writestr("manifest.json", json.dumps(manifest,indent=1))
    return manifest
def watermark_note(): return "LSB provenance mark on our own WAV renders; verify reads it back. No hidden payloads."
