# Initial logical data model

The first slice uses in-memory synthetic fixtures. Target persistence is tenant-scoped and migration-managed.

Core domains: organizations, business_units, projects, environments, memberships, roles, permissions, connectors, credential_references, connections, discovery_runs, capability_manifests, capability_versions, resources, relationships, metrics, events, alerts, incidents, changes, evidence, agents, agent_versions, agent_cards, tasks, evaluations, dashboards, dashboard_versions, panels, workflows, workflow_runs, actions, approvals, policy_decisions, verifications, memory_items, runbooks, audit_events, model_configs and usage_meters.

Every tenant-owned row includes tenant_id; tenant context comes from authenticated membership, never an untrusted request body. Relationship/evidence records include source, observed_at, ingested_at, confidence, method and verification status.