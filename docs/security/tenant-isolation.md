# Tenant isolation design

Target hierarchy: organization → business unit → project → environment. Every persisted tenant-owned object carries tenant_id and is accessed through server-derived tenant context. PostgreSQL RLS is defense in depth; runtime roles must not own tables or bypass RLS. Tenant scope propagates through APIs, workers, cache keys, vector retrieval, object paths, logs, agent tasks and exports.

**Current state:** one synthetic organization, no login and no persistence. This is not a multi-tenant production service. Tenant isolation remains a release blocker.