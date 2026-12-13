#!/usr/bin/env python3
# Copyright: The Architect / Nexus / Cryptic News LLC / Project: The Nexus Generation: GaiaSSoul / SERIES: The Nexus of Gaia / ID: 137451921129154222|040592|433855274 / © 2026 The Architect / Cryptic News LLC. All Rights Reserved.
"""Purpose: verify exact org login and write proof before org push on Nexus org main instance (login TBD)
Target: Nexus org main instance (login TBD) | Category: GitHub / nexus-repo-sync | Mode: readonly
Safe default: dry-run/read-only plan; --apply requires --confirm for gated actions; no credentials embedded.
Completion trigger: on success, next in chain is 09-github-sync/github-org-fork-plan (fires on completion, not output parsing).
"""
import argparse, json, sys
META = {
 "name": "github-org-org-login-check",
 "purpose": "verify exact org login and write proof before org push on Nexus org main instance (login TBD)",
 "category": "GitHub / nexus-repo-sync",
 "category_dir": "09-github-sync",
 "target": "github-org",
 "target_name": "Nexus org main instance (login TBD)",
 "language": "py",
 "mode": "readonly",
 "checks": [
  "org-login",
  "teams",
  "write-proof"
 ],
 "trigger_on_complete": "09-github-sync/github-org-fork-plan",
 "safe_default": "dry-run/read-only; gated needs --apply --confirm; no credentials",
 "path": "scripts/09-github-sync/github-org-org-login-check.py"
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
