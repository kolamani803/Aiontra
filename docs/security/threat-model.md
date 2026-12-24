# Threat model — initial release

Assets: tenant data, connector credentials, capability manifests, operational graph, agent identities, approval records, audit trails and infrastructure privileges.

| Threat | Required control |
|---|---|
| Cross-tenant access | Authenticated membership-derived tenant context, PostgreSQL RLS, non-owner runtime roles and worker-level scoping |
| SSRF through connector URLs | DNS/IP validation on every connection, block loopback/link-local/metadata/private ranges unless allowlisted, TLS validation and DNS-rebinding defenses |
| Prompt injection in MCP metadata/results | Treat remote text as untrusted data; no instruction authority; deterministic validation of model proposals |
| STDIO worker compromise | Isolated constrained workers, resource limits, read-only filesystem and egress controls |
| Credential leakage | Secret references, redacted logs, short-lived scoped tokens; never expose secrets to browser |
| Approval replay/tampering | Bind tenant, actor, connector, operation, target, exact canonical parameters, policy version and expiry |
| Simulation-to-live crossover | Separate simulator and live execution adapters; no simulator route to live executor |
| Supply-chain compromise | Pinned dependencies, image scans, SBOM, signed artifacts and license review |

## Current release risk
No production authentication, database tenancy, real connectors or live execution. Do not place customer data or credentials in this preview. Repository visibility is public. Identity, persistent tenant isolation, connector security, audit durability, resilience and security tests block production release.