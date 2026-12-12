# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""Verify cluster integrity (SHA256+BLAKE2b Merkle) and self-heal:
missing/corrupt files are reconstructed from the single GitHub repository
(git checkout/pull, or raw download when no .git)."""
import json, os, subprocess, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from merkle import build_manifest, verify_manifest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def heal(root, manifest, repo_raw=""):
    result = verify_manifest(root, manifest)
    broken = result["corrupt"] + result["missing"]
    if not broken:
        print(f"VERIFY OK merkle_sha256={manifest['merkle_sha256']} merkle_blake2b={manifest['merkle_blake2b']}")
        return True
    print(f"BROKEN: {broken} — reconstructing from repository")
    if os.path.isdir(os.path.join(root, ".git")):
        remotes = subprocess.run(["git","-C",root,"remote"],capture_output=True,text=True).stdout.strip()
        if remotes:
            subprocess.run(["git","-C",root,"pull","--ff-only"], check=False)
        subprocess.run(["git","-C",root,"checkout","--"]+broken, check=False)
    elif repo_raw:
        for rel in broken:
            url = repo_raw.rstrip("/") + "/" + rel
            dst = os.path.join(root, rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
            print(f"fetch {url}")
            urllib.request.urlretrieve(url, dst)
    result2 = verify_manifest(root, manifest)
    print("HEALED OK" if result2["ok"] else f"STILL BROKEN: {result2}")
    return result2["ok"]

if __name__ == "__main__":
    manifest = json.load(open(os.path.join(ROOT, "manifest.json")))
    config = {}
    cp = os.path.join(ROOT, "config", "cluster.json")
    if os.path.exists(cp): config = json.load(open(cp))
    ok = heal(ROOT, manifest, config.get("repo_raw_url",""))
    sys.exit(0 if ok else 1)
