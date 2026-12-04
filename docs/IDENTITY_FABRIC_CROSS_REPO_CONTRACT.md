# Identity Fabric — Cross-Repository Integration Contract

This repository coordinates approved documentation/build workflows. It is not an identity provider and never handles user passwords, private keys, passkey private material, TOTP seeds, recovery codes or session cookies.

## Repository roles
- Azazeleous/CRYPTIC: canonical identity architecture and policy.
- Azazeleous/OMNI-KERNEL-The-Oracle-Singularity: system integration map.
- Azazeleous/The-Golden-Atlas-Forge: source discovery and compatibility research.
- machackabook/NEXUS-SENTINEL-LEDGER: append-only redacted evidence.
- machackabook/playwright-mcp: isolated browser conformance tests.
- machackabook/nexus-repo-sync: allowlisted dispatch and status aggregation.

## Dispatch policy
1. Allowlist repository, workflow, branch and event type.
2. Require authorized approval for privileged workflows.
3. Use narrowly scoped GitHub Actions secrets; never echo or serialize them.
4. Prefer read-only permissions. Grant write permissions only to workflows that require them.
5. Do not auto-merge, force-push, rewrite history, change account credentials or fan out to every repository.
6. Record target, commit SHA, workflow run ID and observed conclusion.
7. GitHub accepting a dispatch is not proof downstream work succeeded.

## Rollout
Architecture review -> provider capability matrix -> contract tests -> sandbox integration -> operator-approved pilot -> evidence-backed expansion.

Divergence, missing secrets, insufficient permissions, failed tests, unsupported operations or missing approval stop the cascade. Preserve known-good refs. Never retry destructive operations blindly.

## Five build tracks
Identity Control Plane; Hardware Key Enrollment Station; Device Attestation & Trust Registry; Credential Exposure Sentinel; Identity Recovery & Continuity Vault.

Canonical contract: Azazeleous/CRYPTIC/docs/NEXUS_IDENTITY_FABRIC_V1.md.
