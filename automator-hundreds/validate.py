#!/usr/bin/env python3
# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / SERIES: The Nexus of Gaia / ID: 137451921129154222|040592|433855274 / © 2026 The Architect / Cryptic News LLC. All Rights Reserved.
"""Purpose: syntax-check and metadata-check every automator-hundreds script.
Safe default: read-only; never executes the scripts it checks.
Completion trigger: on success, packaging (zip + SHA-256) is next.
"""
import json, pathlib, shutil, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent
HEADER_MARK = "Copyright: The Architect / Nexus / Cryptic News LLC"

def check(path, lang, text):
    errs = []
    if HEADER_MARK not in text: errs.append("missing copyright header")
    if "Purpose:" not in text: errs.append("missing purpose")
    if "Completion trigger:" not in text: errs.append("missing completion trigger")
    if lang == "py":
        try: compile(text, str(path), "exec")
        except SyntaxError as e: errs.append(f"python syntax: {e}")
    elif lang == "sh":
        r = subprocess.run(["bash", "-n", str(path)], capture_output=True, text=True)
        if r.returncode: errs.append(f"bash -n: {r.stderr.strip()}")
    elif lang == "fish":
        if shutil.which("fish"):
            r = subprocess.run(["fish", "-n", str(path)], capture_output=True, text=True)
            if r.returncode: errs.append(f"fish -n: {r.stderr.strip()}")
        else:  # structural fallback: balanced blocks
            opens = sum(1 for ln in text.splitlines()
                        if ln.strip().split(" ")[0] in ("if", "for", "switch", "function", "while", "begin"))
            ends = sum(1 for ln in text.splitlines() if ln.strip() == "end")
            if opens != ends: errs.append(f"fish block balance: {opens} open vs {ends} end")
    elif lang == "ps1":
        if shutil.which("pwsh"):
            r = subprocess.run(["pwsh", "-NoProfile", "-Command",
                                f"[void][scriptblock]::Create((Get-Content -Raw '{path}'))"],
                               capture_output=True, text=True)
            if r.returncode: errs.append(f"pwsh parse: {r.stderr.strip()}")
        else:  # structural fallback: balanced braces/parens outside strings (approx)
            if text.count("{") != text.count("}"): errs.append("ps1 brace imbalance")
            if text.count("(") != text.count(")"): errs.append("ps1 paren imbalance")
            if "param(" not in text: errs.append("ps1 missing param block")
    return errs

def main():
    manifest = json.loads((ROOT / "MANIFEST.json").read_text(encoding="utf-8"))
    by_lang, passed, failed = {}, 0, []
    for m in manifest["scripts"]:
        p = ROOT / m["path"]
        lang = m["language"]
        by_lang.setdefault(lang, [0, 0])
        if not p.exists():
            failed.append((m["path"], ["file missing"])); by_lang[lang][1] += 1; continue
        errs = check(p, lang, p.read_text(encoding="utf-8"))
        if errs: failed.append((m["path"], errs)); by_lang[lang][1] += 1
        else: passed += 1; by_lang[lang][0] += 1
    print(f"total={len(manifest['scripts'])} pass={passed} fail={len(failed)}")
    for lang, (ok, bad) in sorted(by_lang.items()):
        note = ""
        if lang == "fish" and not shutil.which("fish"): note = " (structural check; fish not installed)"
        if lang == "ps1" and not shutil.which("pwsh"): note = " (structural check; pwsh not installed)"
        print(f"  {lang}: pass={ok} fail={bad}{note}")
    for path, errs in failed[:20]:
        print("FAIL", path, "; ".join(errs))
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
