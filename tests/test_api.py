from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health_explicitly_simulated():
 r=client.get("/healthz");assert r.status_code==200 and r.json()["mode"]=="SIMULATION"
def test_six_scenarios():
 assert len(client.get("/api/v1/scenarios").json())==6
def test_cross_connector_evidence():
 d=client.get("/api/v1/overview?scenario=storage-latency").json()
 assert len({e["source"] for e in d["events"]})>=4 and d["hypotheses"][0]["evidence"]
def test_invalid_scenario_rejected():
 assert client.get("/api/v1/overview?scenario=unknown").status_code==404
def test_approval_binding_rejects_tampering():
 a=client.post("/api/v1/approvals",json={"action":"scale_preview","target":"demo-app","parameters":{"replicas":4}}).json()
 bad=client.post("/api/v1/approvals/decision",json={"approval_id":a["id"],"decision":"approve","binding":"tampered"})
 assert bad.status_code==409
 good=client.post("/api/v1/approvals/decision",json={"approval_id":a["id"],"decision":"approve","binding":a["binding"]})
 assert good.status_code==200 and "No live execution path" in good.json()["execution"]
def test_live_actions_disabled():
 assert client.get("/api/v1/system").json()["live_actions_enabled"] is False
