#!/usr/bin/env python3
"""Persist validated public engrams delivered by repository_dispatch."""
from __future__ import annotations
import json, os, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from nexus_transport import TransportError, canonical_bytes, validate_envelope

def main() -> int:
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    if not event_path:
        print("GITHUB_EVENT_PATH is required", file=sys.stderr)
        return 2
    event = json.loads(Path(event_path).read_text(encoding="utf-8"))
    if event.get("action") != "nexus.engram.v1":
        print("Unsupported repository_dispatch action", file=sys.stderr)
        return 2
    envelope = validate_envelope(event.get("client_payload", {}).get("engram"))
    inbox = ROOT / "docs" / "engram" / "inbox"
    inbox.mkdir(parents=True, exist_ok=True)
    target = inbox / f"{envelope['engram_id']}.json"
    payload = canonical_bytes(envelope) + b"\n"
    if target.exists():
        if target.read_bytes() != payload:
            raise TransportError(f"ID collision: {envelope['engram_id']}")
        outcome = "DUPLICATE_READBACK_MATCH"
    else:
        target.write_bytes(payload)
        outcome = "ACCEPTED_QUARANTINED"
    receipt = {"schema": "nexus.transport.receipt.v1", "engram_id": envelope["engram_id"],
               "content_hash": envelope["content_hash"], "outcome": outcome,
               "received_at": datetime.now(timezone.utc).isoformat(),
               "workflow_run_id": os.environ.get("GITHUB_RUN_ID", ""),
               "source_identity": envelope["source_identity"]}
    ledger = ROOT / "docs" / "engram" / "transport-receipts.jsonl"
    with ledger.open("ab") as stream:
        stream.write(canonical_bytes(receipt) + b"\n")
    print(json.dumps(receipt, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except TransportError as exc:
        print(json.dumps({"status": "REJECTED", "error": str(exc)}), file=sys.stderr)
        raise SystemExit(1)
