# AIONTHRA

Universal Enterprise AI Operating System — governed intelligence and autonomous operations for hybrid enterprise environments.

> Initial release: foundation + simulated operations preview. All seeded tenants, connectors, telemetry, incidents, agents and actions are synthetic. This is an evolving implementation, not a claim that every feature in the master specification is production complete.

## Local quick start

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://localhost:8000`; API docs at `/docs`; health at `/healthz`.

## Initial slice
- FastAPI modular-monolith foundation and versioned API.
- Enterprise command center with explicit simulation labeling.
- Synthetic hybrid connector inventory and normalized capability manifests.
- Evidence-linked cross-platform incident correlation and ranked hypotheses.
- Provenance-aware graph projection.
- Binding-checked, simulation-only approval flow; no live executor.
- Six deterministic scenarios: storage latency, high CPU, network degradation, certificate expiry, deployment regression and cascading impact.

## Safety boundary
No live MCP server is contacted. No live infrastructure write path exists. Authentication, persistent tenant isolation, PostgreSQL, remote MCP transport, real agent runtime, AutoDash generation and production hardening remain future milestones. Do not use with customer data or credentials.

## Tests
`pytest -q`

See `docs/` for architecture, security, implementation tracking and operational guidance.