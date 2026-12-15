# Repository Sync ↔ GAIA Memory Fabric

Status: declarative integration binding; central Memory Fabric v2 is merged in `machackabook/NEXUS-SENTINEL-LEDGER` main. Runtime transport remains disabled pending authenticated endpoint, scoped credentials and integration tests.

The sync engine is the transport coordinator, not the memory authority. It may emit sync and dispatch receipts and may consume explicitly approved sync requests.

## Preserve existing safeguards

- Keep fast-forward-only behavior.
- `DIVERGED` remains a review state: never auto-merge, rebase, force-reset or overwrite.
- Keep `CASCADE_TOKEN` in GitHub Actions Secrets or a device environment; never echo or commit it.
- Do not add another hourly workflow; preserve the existing cascade/evolution controllers.
- Cross-repository push remains disabled unless the operator explicitly configures scoped credentials and an allowlist.
- Preserve append-only hop and ledger receipts.

## Memory integration

Use `GAIA_MEMORY_EVENT_V1` from NEXUS-SENTINEL-LEDGER. Emit `sync.receipt` and `dispatch.receipt`; consume only `approved.sync.request`. A sync receipt should contain source/destination repository, source and target commit SHAs, decision, timestamp and outcome—not credentials or source payloads.

## Safe activation sequence

Preflight → compare → verify → create receipt → require explicit authorization → dispatch. A memory event never authorizes a repository write by itself.
