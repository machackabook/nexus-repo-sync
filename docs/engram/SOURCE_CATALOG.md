# NEXUS / GAIA Source Catalog

Retrieved from the connected GitHub account during the 2026-12-15 implementation pass. Paths below identify the source of truth; commit references pin the inspected repository revision.

## Primary runtime

Repository: https://github.com/machackabook/Nexus_Core  
Inspected commit: 34cf6d27dac85ef3e004cccd9fd36706c7a25e56

| File | Blob SHA | What it contains | Observed state |
|---|---|---|---|
| gaia/nexus/providers/colab_gemini.py | bc3935d93444fba872eabbe63e510f20ba7315d5 | SSH/stdin Gemini backend client and execution receipt | Implemented; live host execution not verified in this pass |
| gaia/nexus/gateway.py | eb252fb81a864c7c0f0f366d2393e410499634ae | Local HTTP health and Gemini generation routes | Implemented; downstream reachability not established by health route alone |
| gaia/nexus/bridge.py | 5199ddba2799052856ee4891c4f2619af5b5e678 | Local bridge handshake and Colab Gemini invocation | Implemented; handshake log is not independent remote proof |
| gaia/nexus/registry/colab-gemini-backend.v1.json | ff046487784fe225b8285c35ea20675bffefa1ee | Gemini route, credential boundary, implementation lineage, required smoke test | INTEGRATION_SUBSTRATE; promotion requires live smoke and ADAM verification |
| docs/COLAB-GEMINI-BACKEND.md | eff11a8cbe0febefcef4904599a0fe8003b1c64c | SSH contract, client environment, Colab-side secret boundary | Documentation present |

## Drive / Colab federation

Repository: machackabook/Nexus_Core  
Inspected commit: 34cf6d27dac85ef3e004cccd9fd36706c7a25e56

- docs/MULTIACCOUNT-DRIVE-COLAB-FEDERATION.md
- gaia/nexus/registry/multiaccount-drive-colab.v2.json

The registry search result explicitly records live Drive scan as NOT_RUN and cross-account runtime access as PENDING_COLAB_RUN. The connected ChatGPT Drive session is not exported into Colab.

## Durable coordination and provenance

### Public coordination repository

Repository: machackabook/nexus-repo-sync  
Inspected main revision before this transport implementation: c1978a8b0d5f9a9af74eb3027489d862b3559a30

- docs/engram/ENGRAM_INDEX.md — required source fields and quarantine-to-promotion flow; blob SHA fb088978bf1fc945ec7997ca2aa08e893049e431
- docs/engram/2026-09-15-universal-convergence.md — integration directive and known gaps; blob SHA 9246bb68df832364593bc57287e9d4b4a6b47faf
- README.md — describes this repository as the versioned coordination/evidence plane and documents the existing cascade policy

### Private evidence repository

Repository: machackabook/NEXUS-SENTINEL-LEDGER

- README.md — append-only claim surface, remedy engine, and NCBRE integration boundaries; blob SHA 923881f764b76871874c68c68fb95a67e25cdd1f
- mesh/REPOS.manifest.json — downstream repository inventory; blob SHA 6ccb0e828ced9777f8283ffda13945af18ce4aff
- mesh/ENV.template — local environment template; blob SHA fb1781d8ac5adc75fd9902eb9dc1ab540ebb7a19

The Sentinel repository is private. Do not mirror its private records into the public coordination repository.

## NEXUS project repository

Repository: machackabook/NEXUS

The inspected README is a legacy Project Chimera infographic, not the current NEXUS runtime entry point. It should be retained as historical material rather than treated as the implementation source.

## Transport now present in nexus-repo-sync

- nexus_transport.py — authenticated repository_dispatch sender and Contents API read-back verifier
- scripts/engram_receiver.py — receiver-side validation, quarantine storage, and receipt append
- .github/workflows/engram-transport.yml — receiver workflow
- tests/test_nexus_transport.py — envelope and security-boundary tests
- docs/engram/TRANSPORT-IMPLEMENTATION.md — setup and operating contract

## Evidence rules

A source file proves that code is present. It does not prove that an external Colab runtime, Drive account, MacBook, phone, or other node is online. Only a live handshake followed by a durable receiving-side receipt and hash-matched read-back can establish that connection.
