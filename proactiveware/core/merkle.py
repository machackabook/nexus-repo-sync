# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""SHA-256 + BLAKE2b Merkle tree over project files."""
import hashlib, json, os

def leaf_hashes(path):
    h256 = hashlib.sha256(); hb2 = hashlib.blake2b(digest_size=32)
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h256.update(chunk); hb2.update(chunk)
    return h256.hexdigest(), hb2.hexdigest()

def merkle_root(leaves):
    """leaves: list of hex strings. Pairwise SHA256(left||right), odd duplicated."""
    if not leaves:
        return hashlib.sha256(b"").hexdigest()
    level = [bytes.fromhex(x) for x in leaves]
    while len(level) > 1:
        nxt = []
        for i in range(0, len(level), 2):
            left = level[i]; right = level[i+1] if i+1 < len(level) else left
            nxt.append(hashlib.sha256(left + right).digest())
        level = nxt
    return level[0].hex()

def build_manifest(root, exclude=("manifest.json", ".git", "__pycache__", "data", "vault")):
    files = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in exclude]
        for name in sorted(filenames):
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, root)
            if rel in exclude or rel.startswith(".git" + os.sep):
                continue
            s, b = leaf_hashes(full)
            files[rel] = {"sha256": s, "blake2b": b, "size": os.path.getsize(full)}
    leaves = [files[k]["sha256"] for k in sorted(files)]
    leaves_b2 = [files[k]["blake2b"] for k in sorted(files)]
    return {"version": 1, "files": files,
            "merkle_sha256": merkle_root(leaves),
            "merkle_blake2b": merkle_root(leaves_b2)}

def verify_manifest(root, manifest):
    bad, missing = [], []
    for rel, meta in manifest["files"].items():
        full = os.path.join(root, rel)
        if not os.path.exists(full):
            missing.append(rel); continue
        s, b = leaf_hashes(full)
        if s != meta["sha256"] or b != meta["blake2b"]:
            bad.append(rel)
    ok = not bad and not missing
    # Recompute roots from manifest leaves to detect manifest tampering
    leaves = [manifest["files"][k]["sha256"] for k in sorted(manifest["files"])]
    root_ok = merkle_root(leaves) == manifest["merkle_sha256"]
    return {"ok": ok and root_ok, "corrupt": bad, "missing": missing, "merkle_ok": root_ok}
