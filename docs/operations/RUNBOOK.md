# Operations runbook

## Local start
pip install -r requirements.txt && uvicorn app.main:app --host 0.0.0.0 --port 8000

## Health
GET /healthz returns service health and explicit SIMULATION mode.

## Logging and safety
Initial preview uses platform stdout/stderr. Do not log credentials or customer payloads. Do not connect customer systems or add secrets to this demo release.

## Rollback
For a failed preview deploy, roll back to the previous successful hosting-platform deploy. Preserve simulation-only mode until live integration security gates pass.