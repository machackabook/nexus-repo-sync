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

 
## PHASE X — GOD / APEX / ADAM gated cascade policy

Cross-repository Phase X propagation is limited to non-destructive documentation, tests, static analysis, provenance and security-hardening artifacts. It must never trigger credential rotation, password changes, session/token revocation, passkey/authenticator deletion, recovery-factor changes, account lockout, production enrollment or device de-registration.

Before any cross-repository promotion:
1. GOD active policy reference/version/signature/digest and activation boundary are verified. Private policy contents and keys never enter GitHub.
2. APEX VALIDATOR independently checks authority, active policy, proposer legitimacy, source commit, provenance, signatures, tests, security, justice and evidence completeness.
3. ADAM follows Observe -> Propose -> Validate -> Promote; each transition is recorded and bound to the immutable proposal digest.
4. Promotion requires GOD authority AND APEX approval AND GCF finality AND HCCGN proof AND justice. EVE independently verifies and preserves dissent.
5. Any missing, unknown, stale, failed or dissenting predicate blocks the cascade. No auto-merge, bypass, self-approval or retry that changes scope.
6. Each target repo is allowlisted and receives only the approved artifact/commit metadata. No credentials, secrets, provider tokens or private identity data cross repositories.
7. Record source commit, target commit, workflow run ID, proposal digest and signed redacted gate receipts. A dispatch acknowledgement is not proof of downstream promotion.

Planning permission is not execution permission. A successful docs update or CI run does not imply live identity state was changed. The live GOD policy remains authoritative; this document is a contract, not evidence that a governance gate has passed.
