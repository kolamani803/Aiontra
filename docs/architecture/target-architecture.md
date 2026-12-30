# AIONTHRA target architecture

AIONTHRA is a universal enterprise AI operating system, not an MCP-only gateway. MCP is one integration protocol. Start with a modular monolith and extract services only when scale, isolation or ownership requires it. LLMs interpret and propose; deterministic services validate, authorize and execute. Every important result carries evidence, provenance, confidence and freshness.

## Logical planes
1. Experience: admin/customer portals, command center, schema-driven AutoDash and approvals.
2. SaaS control plane: tenant, identity, connector, capability, agent, dashboard, policy, subscription and usage registries.
3. Intelligence plane: semantic discovery, ontology, resource graph, correlation, blast-radius analysis and operational memory.
4. Agent control plane: governed agent factory, registry, A2A identities, runtime, delegation, evaluations and orchestration.
5. Autonomous operations: investigate → plan → simulate → authorize → execute → verify → learn. Temporal is the intended durable workflow engine.
6. Integration/data plane: MCP Streamable HTTP and isolated STDIO workers, vendor APIs, webhooks, events and telemetry. ContextForge is a gateway component, not the SaaS control plane.
7. Trust/observability: OIDC, workload identity, Vault/cloud secrets, OPA, audit, OpenTelemetry, metrics, logs and traces.

## Current 0.1.0 boundary
FastAPI modular-monolith foundation and browser command center. Six deterministic synthetic incident scenarios, capability manifest examples, connector inventory, provenance-aware graph response, ranked correlation hypotheses and approval-binding behavior. All data is synthetic. No remote MCP transport, persistent database, production identity, external agent runtime, live executor or real vendor connector is present.

## Planned evolution
PostgreSQL + RLS; isolated MCP workers; Streamable HTTP/STDIO discovery; versioned capability manifests and drift detection; graph/ontology and memory; A2A agent runtime and evaluations; declarative AutoDash; OPA policy and durable approvals; Temporal workflows; observability, DR, SBOM and commercial hardening.