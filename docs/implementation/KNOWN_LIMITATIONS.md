# Known limitations

1. All demo data is deterministic synthetic data, not customer telemetry.
2. No real MCP server connection or vendor API integration.
3. Connector authentication, secret storage and isolated STDIO workers are not implemented.
4. Data is in memory; restart clears approval records.
5. No production login, RBAC, PostgreSQL RLS or multi-tenant persistence.
6. Agent roster is illustrative; no agent runtime, A2A transport or LLM reasoning is active.
7. Command center is fixed UI; AutoDash schema generation/editor is pending.
8. Approval decisions only alter demo state; no live executor or rollback engine.
9. No production observability, backup/restore, DR or SBOM pipeline.