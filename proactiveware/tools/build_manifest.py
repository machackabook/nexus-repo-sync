import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "core"))
from merkle import build_manifest
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
m = build_manifest(root)
json.dump(m, open(os.path.join(root,"manifest.json"),"w"), indent=2, sort_keys=True)
print(f"files={len(m['files'])} merkle_sha256={m['merkle_sha256']} merkle_blake2b={m['merkle_blake2b']}")
