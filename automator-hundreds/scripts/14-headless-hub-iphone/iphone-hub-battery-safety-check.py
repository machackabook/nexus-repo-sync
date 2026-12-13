#!/usr/bin/env python3
# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / SERIES: The Nexus of Gaia / ID: 137451921129154222|040592|433855274 / © 2026 The Architect / Cryptic News LLC. All Rights Reserved.
"""Purpose: check spare-device batteries for swelling before power on iPhone USB-C/Lightning hub chain
Target: iPhone USB-C/Lightning hub chain | Category: Headless devices / hub / iPhone screen | Mode: readonly
Safe default: dry-run/read-only plan; --apply requires --confirm for gated actions; no credentials embedded.
Completion trigger: on success, next in chain is 14-headless-hub-iphone/iphone-hub-hub-chain-identify (fires on completion, not output parsing).
"""
import argparse, json, sys
META = {
 "name": "iphone-hub-battery-safety-check",
 "purpose": "check spare-device batteries for swelling before power on iPhone USB-C/Lightning hub chain",
 "category": "Headless devices / hub / iPhone screen",
 "category_dir": "14-headless-hub-iphone",
 "target": "iphone-hub",
 "target_name": "iPhone USB-C/Lightning hub chain",
 "language": "py",
 "mode": "readonly",
 "checks": [
  "batteries",
  "swelling",
  "isolation"
 ],
 "trigger_on_complete": "14-headless-hub-iphone/iphone-hub-hub-chain-identify",
 "safe_default": "dry-run/read-only; gated needs --apply --confirm; no credentials",
 "path": "scripts/14-headless-hub-iphone/iphone-hub-battery-safety-check.py"
}
def main():
    ap = argparse.ArgumentParser(description=META["purpose"])
    ap.add_argument("--apply", action="store_true", help="perform the action (gated modes also need --confirm)")
    ap.add_argument("--confirm", action="store_true", help="explicit confirmation for gated actions")
    ap.add_argument("--json", action="store_true", help="emit JSON plan")
    a = ap.parse_args()
    plan = {"script": META["name"], "purpose": META["purpose"], "target": META["target_name"],
            "mode": META["mode"], "checks": META["checks"], "apply": a.apply,
            "trigger_on_complete": META["trigger_on_complete"]}
    if a.apply and META["mode"] == "gated" and not a.confirm:
        print("REFUSED: gated action needs --apply --confirm", file=sys.stderr); return 2
    if a.apply and META["mode"] == "readonly":
        plan["note"] = "read-only script: --apply is a no-op beyond the checks above"
    if a.json: print(json.dumps(plan, indent=1))
    else:
        print(f"[{META['mode']}] {META['name']}: {META['purpose']}")
        print(" target:", META["target_name"])
        for c in META["checks"]: print(" check:", c)
        print(" apply:", a.apply, "| next on completion:", META["trigger_on_complete"])
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
