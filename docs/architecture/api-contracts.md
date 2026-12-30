# API contracts (v1)

| Method | Path | Purpose | State |
|---|---|---|---|
| GET | /healthz | Runtime health | Implemented |
| GET | /api/v1/system | Build and safety flags | Implemented |
| GET | /api/v1/scenarios | Deterministic scenarios | Implemented |
| GET | /api/v1/overview?scenario= | Command-center snapshot | Synthetic |
| GET | /api/v1/connectors | Connector inventory | Synthetic |
| GET | /api/v1/capabilities | Normalized capability manifests | Synthetic |
| GET | /api/v1/graph?scenario= | Provenance-aware graph projection | Synthetic |
| GET | /api/v1/agents | Agent registry snapshot | Synthetic |
| POST | /api/v1/approvals | Create simulation approval | In-memory |
| POST | /api/v1/approvals/decision | Binding-checked demo decision | No executor |

OpenAPI is served at /docs. Future write endpoints require authenticated actor, tenant scope, idempotency key, policy decision, approval binding and immutable audit evidence. Connector credentials must be secret references, never plaintext request-body values.