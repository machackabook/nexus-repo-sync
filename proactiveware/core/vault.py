# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / ID: 137451921129154222|040592|433855274
"""File vault: ChaCha20 stream + HMAC-SHA256 encrypt-then-MAC, PBKDF2 key.
Pure stdlib. Password from env NEXUS_VAULT_PASSWORD or prompt; never stored."""
import hashlib, hmac, os, struct, sys

def _rotl(v, c): return ((v << c) & 0xffffffff) | (v >> (32 - c))
def _qr(x, a, b, c, d):
    x[a] = (x[a] + x[b]) & 0xffffffff; x[d] = _rotl(x[d] ^ x[a], 16)
    x[c] = (x[c] + x[d]) & 0xffffffff; x[b] = _rotl(x[b] ^ x[c], 12)
    x[a] = (x[a] + x[b]) & 0xffffffff; x[d] = _rotl(x[d] ^ x[a], 8)
    x[c] = (x[c] + x[d]) & 0xffffffff; x[b] = _rotl(x[b] ^ x[c], 7)

def chacha20(key, nonce, data, counter=0):
    consts = [0x61707865, 0x3320646e, 0x79622d32, 0x6b206574]
    kw = list(struct.unpack("<8I", key)); nw = list(struct.unpack("<3I", nonce))
    out = bytearray()
    for block_i in range((len(data) + 63) // 64):
        state = consts + kw + [counter + block_i] + nw
        work = state[:]
        for _ in range(10):
            _qr(work,0,4,8,12); _qr(work,1,5,9,13); _qr(work,2,6,10,14); _qr(work,3,7,11,15)
            _qr(work,0,5,10,15); _qr(work,1,6,11,12); _qr(work,2,7,8,13); _qr(work,3,4,9,14)
        keystream = struct.pack("<16I", *[((work[i] + state[i]) & 0xffffffff) for i in range(16)])
        chunk = data[block_i*64:(block_i+1)*64]
        out.extend(bytes(a ^ b for a, b in zip(chunk, keystream)))
    return bytes(out)

def _keys(password, salt):
    km = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200000, dklen=64)
    return km[:32], km[32:]

def encrypt(password, plaintext):
    salt, nonce = os.urandom(16), os.urandom(12)
    enc_key, mac_key = _keys(password, salt)
    ct = chacha20(enc_key, nonce, plaintext)
    tag = hmac.new(mac_key, salt + nonce + ct, hashlib.sha256).digest()
    return b"NXV1" + salt + nonce + tag + ct

def decrypt(password, blob):
    if blob[:4] != b"NXV1": raise ValueError("not a Nexus vault file")
    salt, nonce, tag, ct = blob[4:20], blob[20:32], blob[32:64], blob[64:]
    enc_key, mac_key = _keys(password, salt)
    expect = hmac.new(mac_key, salt + nonce + ct, hashlib.sha256).digest()
    if not hmac.compare_digest(tag, expect): raise ValueError("vault MAC mismatch: wrong password or tampered")
    return chacha20(enc_key, nonce, ct)

if __name__ == "__main__":
    import getpass
    cmd, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
    pw = os.environ.get("NEXUS_VAULT_PASSWORD") or getpass.getpass("Vault password: ")
    data = open(src, "rb").read()
    out = encrypt(pw, data) if cmd == "encrypt" else decrypt(pw, data)
    open(dst, "wb").write(out); print(f"{cmd} ok: {src} -> {dst} ({len(out)} bytes)")
