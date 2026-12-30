# ADR-0001: Start with a modular monolith

- Status: Accepted for foundation
- Decision: Use FastAPI with explicit domain modules and versioned API contracts. Extract independently deployable services only when justified by scaling, isolation or ownership.
- Rationale: Early product stage favors clear boundaries and a small operational footprint over premature microservices.
- Consequences: Domain interfaces remain explicit; tenant boundaries must not be bypassed; durable workflows can later move to Temporal workers.