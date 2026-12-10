# NEXUS NCBRE Repository Synchronization Contract v1

**Status:** additive integration contract; no automatic cross-repository writes are enabled.

## Purpose

NCBRE uses a GitHub repository whose Git object format is SHA-256. Some Git clients and hosted runners may still initialize SHA-1 repositories by default and fail with an object-format mismatch. This contract defines a safe synchronization fallback without rewriting provenance.

## Synchronization modes

### Native Git mode
Use native fetch/pull only when the local Git client and remote negotiate the same object format. Preserve commit graph, tags, branch ancestry, and signatures. Updates must be fast-forward-only.

### Archive snapshot mode
When native object-format compatibility is unavailable, retrieve an archive for an exact immutable commit SHA. Treat it as a source snapshot, not a clone:

- record the full 64-character commit identifier returned by GitHub;
- record the archive URL, retrieval timestamp, and archive SHA-256;
- verify extracted file hashes and expected manifest;
- mark the snapshot `ARCHIVE_SNAPSHOT`, never `FULL_GIT_HISTORY`;
- do not invent parent commits, tags, signatures, or branch ancestry;
- do not push the archive back as a replacement for the source repository.

## NCBRE handoff

A synchronization receipt may include repository full name, ref/commit, object format, mode, archive digest, file manifest digest, retrieval timestamp, and verification state. Do not include credentials or private endpoints.

## Safety invariants

- Fast-forward-only for native Git mode.
- Divergence stops for review; no reset, force-push, or automatic merge.
- Historical receipts and branches are preserved.
- Archive snapshots are read-only evidence inputs.
- Any cross-repository write requires a separate authorized action and review.

## Acceptance

Pin the NCBRE source commit, implement object-format detection, verify archive digests, and test divergence rejection before enabling automation.
