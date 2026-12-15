# NEXUS Engram Transport — Implementation

Target: machackabook/nexus-repo-sync  
Receiver: GitHub Actions repository-dispatch workflow  
Protocol: nexus.engram.v1

## What is connected

1. A source node validates a structured engram and its SHA-256 content hash.
2. The client sends a GitHub repository_dispatch event to this repository.
3. GitHub Actions validates the envelope again.
4. The receiver writes the engram to docs/engram/inbox/<engram_id>.json.
5. The receiver appends a receipt to docs/engram/transport-receipts.jsonl.
6. The sender reads the stored file back through the GitHub Contents API and compares the ID and content hash.

A dispatch response means GitHub accepted the event. It does not mean the receiver completed. Only verify after the workflow writes the file establishes read-back success.

## Security boundary

This repository is public. The receiver accepts only sensitivity=PUBLIC engrams, requires status=QUARANTINED, verifies the canonical content hash, rejects credential-shaped strings, and refuses ID collisions. Private Memory Fabric contents, tokens, OAuth material, device secrets, and raw private chat must stay in a private store.

Promotion out of quarantine remains a separate reviewed operation. A transport receipt is not an ADAM promotion receipt.

## Install and use

Python 3.10+; standard library only.

Set a GitHub token in the caller environment. The token must be able to create repository dispatch events and read repository contents. For a fine-grained token, grant the repository permissions required by the dispatch and Contents endpoints. Never put the token in a file or command-line argument.

    export GH_TOKEN="..."
    python3 nexus_transport.py status
    python3 nexus_transport.py validate path/to/public-engram.json
    python3 nexus_transport.py publish path/to/public-engram.json
    python3 nexus_transport.py verify YOUR-ENGRAM-ID

The token is read from GH_TOKEN or GITHUB_TOKEN. The client never prints it.

## Files

- nexus_transport.py — authenticated GitHub API client, envelope validation, dispatch, read-back.
- scripts/engram_receiver.py — event validation and durable receipt writer.
- .github/workflows/engram-transport.yml — receiver workflow and unit-test gate.
- tests/test_nexus_transport.py — schema, hash, sensitivity, promotion, and credential tests.
- docs/engram/inbox/ — accepted public-safe engrams.
- docs/engram/transport-receipts.jsonl — append-only receive receipts.

## Existing source integrations

### NEXUS Core / Gemini

Existing files in machackabook/Nexus_Core:
- gaia/nexus/providers/colab_gemini.py
- gaia/nexus/gateway.py
- gaia/nexus/bridge.py
- gaia/nexus/registry/colab-gemini-backend.v1.json
- docs/COLAB-GEMINI-BACKEND.md

The documented route is local NEXUS process to SSH host colab, then Colab backend and Gemini API. The API credential stays on the Colab side. The registry requires a live backend smoke test and ADAM verification before promotion. This repository change does not claim live Colab execution.

### Drive / Colab federation

machackabook/Nexus_Core/docs/MULTIACCOUNT-DRIVE-COLAB-FEDERATION.md and gaia/nexus/registry/multiaccount-drive-colab.v2.json document the Drive/Colab integration. The inspected registry records live Drive scan and Colab runtime access as pending/not run. This transport does not reuse ChatGPT connector credentials inside Colab.

### Historical convergence source

docs/engram/2026-09-15-universal-convergence.md and docs/engram/ENGRAM_INDEX.md define GitHub as the durable evidence plane and require authenticated transport, authorization, durable state, and receiver-side verification.

## Activation boundary

The client, receiver, and workflow implement the transport path. A live round trip still requires an independently supplied token and receiver execution. This ChatGPT GitHub connection can write repository files, but it cannot export its OAuth session as a reusable token for Termux, MacBook, Colab, or another agent. Each external participant must authenticate independently.

No remote node is declared online until its own handshake and read-back receipt exist.
