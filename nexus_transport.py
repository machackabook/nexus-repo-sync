#!/usr/bin/env python3
"""Authenticated, hash-checked transport for public-safe NEXUS engrams."""
from __future__ import annotations
import argparse, base64, hashlib, json, os, re, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path
from typing import Any

API = "https://api.github.com"
DEFAULT_REPO = "machackabook/nexus-repo-sync"
EVENT_TYPE = "nexus.engram.v1"
SCHEMA = "nexus.engram.v1"
MAX_ENVELOPE_BYTES = 60000
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{2,127}$")
SECRET_RE = re.compile(
    r"(?i)(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
    r"AIza[0-9A-Za-z_-]{20,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|"
    r"Bearer\s+[A-Za-z0-9._~+/=-]{16,}|(?:api[_-]?key|client_secret)\s*[:=]\s*['\"]?[^\s'\"]{12,})"
)

class TransportError(RuntimeError):
    pass

def canonical_bytes(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

def content_digest(content: Any) -> str:
    return hashlib.sha256(canonical_bytes(content)).hexdigest()

def validate_envelope(envelope: Any) -> dict[str, Any]:
    if not isinstance(envelope, dict):
        raise TransportError("Envelope must be a JSON object")
    required = {"schema", "engram_id", "class", "source_identity", "source_location",
                "observed_at", "content", "content_hash", "provenance", "sensitivity",
                "status", "related_engram_ids"}
    missing = sorted(required - envelope.keys())
    if missing:
        raise TransportError("Missing required fields: " + ", ".join(missing))
    if envelope["schema"] != SCHEMA:
        raise TransportError("Unsupported schema")
    if not isinstance(envelope["engram_id"], str) or not ID_RE.fullmatch(envelope["engram_id"]):
        raise TransportError("engram_id must be 3-128 safe filename characters")
    if not isinstance(envelope["class"], str) or envelope["class"] not in {"SOURCE", "SYNTHESIS", "DECISION", "OPEN", "STATUS"}:
        raise TransportError("Unsupported engram class")
    if not isinstance(envelope["sensitivity"], str) or envelope["sensitivity"] != "PUBLIC":
        raise TransportError("Only PUBLIC projections may enter this repository")
    if not isinstance(envelope["status"], str) or envelope["status"] != "QUARANTINED":
        raise TransportError("New engrams must enter QUARANTINED")
    for field in ("source_identity", "source_location", "observed_at", "provenance"):
        if not isinstance(envelope[field], str) or not envelope[field].strip():
            raise TransportError(f"{field} must be a non-empty string")
    related = envelope["related_engram_ids"]
    if not isinstance(related, list) or not all(isinstance(x, str) and ID_RE.fullmatch(x) for x in related):
        raise TransportError("related_engram_ids must be a list of safe IDs")
    if envelope["content_hash"] != content_digest(envelope["content"]):
        raise TransportError("content_hash does not match canonical content")
    if SECRET_RE.search(canonical_bytes(envelope).decode("utf-8")):
        raise TransportError("Credential-shaped content rejected")
    if len(canonical_bytes(envelope)) > MAX_ENVELOPE_BYTES:
        raise TransportError(f"Envelope exceeds {MAX_ENVELOPE_BYTES} byte limit")
    return envelope

def load_envelope(path: str | Path) -> dict[str, Any]:
    try:
        return validate_envelope(json.loads(Path(path).read_text(encoding="utf-8")))
    except (OSError, json.JSONDecodeError) as exc:
        raise TransportError(f"Cannot read envelope: {exc}") from exc

def _token() -> str:
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        raise TransportError("Set GH_TOKEN or GITHUB_TOKEN with permission to dispatch and read repository contents")
    return token

def _url(repo: str, suffix: str = "") -> str:
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
        raise TransportError("Repository must be owner/name")
    return f"{API}/repos/{repo}{suffix}"

def _request(method: str, url: str, payload: dict[str, Any] | None = None) -> tuple[int, bytes]:
    headers = {"Accept": "application/vnd.github+json", "Authorization": f"Bearer {_token()}",
               "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "NEXUS-Engram-Transport/1.0"}
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = canonical_bytes(payload)
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read(2000).decode("utf-8", "replace")
        raise TransportError(f"GitHub API {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise TransportError(f"GitHub transport failed: {exc.reason}") from exc

def publish(envelope: dict[str, Any], repo: str = DEFAULT_REPO) -> dict[str, Any]:
    envelope = validate_envelope(envelope)
    code, _ = _request("POST", _url(repo, "/dispatches"),
                       {"event_type": EVENT_TYPE, "client_payload": {"engram": envelope}})
    if code != 204:
        raise TransportError(f"Unexpected dispatch response: HTTP {code}")
    return {"status": "DISPATCH_ACCEPTED", "repository": repo, "engram_id": envelope["engram_id"],
            "readback": "PENDING_RECEIVER_WORKFLOW"}

def verify(engram_id: str, repo: str = DEFAULT_REPO) -> dict[str, Any]:
    if not ID_RE.fullmatch(engram_id):
        raise TransportError("Invalid engram ID")
    path = urllib.parse.quote(f"docs/engram/inbox/{engram_id}.json", safe="/")
    code, body = _request("GET", _url(repo, "/contents/" + path))
    if code != 200:
        raise TransportError(f"Unexpected readback response: HTTP {code}")
    record = json.loads(body)
    envelope = validate_envelope(json.loads(base64.b64decode(record["content"]).decode("utf-8")))
    if envelope["engram_id"] != engram_id:
        raise TransportError("Readback ID mismatch")
    return {"status": "READBACK_VERIFIED", "repository": repo,
            "path": f"docs/engram/inbox/{engram_id}.json",
            "content_hash": envelope["content_hash"], "blob_sha": record.get("sha")}

def status(repo: str = DEFAULT_REPO) -> dict[str, Any]:
    if not (os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")):
        return {"status": "TOKEN_REQUIRED", "repository": repo,
                "transport": "GitHub repository_dispatch", "required_environment": "GH_TOKEN"}
    code, body = _request("GET", _url(repo))
    meta = json.loads(body)
    return {"status": "AUTHENTICATED_READ", "repository": meta["full_name"], "visibility": meta["visibility"],
            "default_branch": meta["default_branch"], "transport": "GitHub repository_dispatch"}

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="NEXUS authenticated engram transport")
    parser.add_argument("--repo", default=DEFAULT_REPO)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status")
    check = sub.add_parser("validate"); check.add_argument("envelope")
    send = sub.add_parser("publish"); send.add_argument("envelope")
    read = sub.add_parser("verify"); read.add_argument("engram_id")
    args = parser.parse_args(argv)
    try:
        if args.command == "status": result = status(args.repo)
        elif args.command == "validate":
            item = load_envelope(args.envelope)
            result = {"status": "VALID", "engram_id": item["engram_id"], "content_hash": item["content_hash"]}
        elif args.command == "publish": result = publish(load_envelope(args.envelope), args.repo)
        else: result = verify(args.engram_id, args.repo)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (TransportError, KeyError, ValueError) as exc:
        print(json.dumps({"status": "ERROR", "error": str(exc)}), file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
