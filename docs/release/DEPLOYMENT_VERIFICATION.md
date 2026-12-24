# Deployment verification

Status: Not deployed yet.

Target: Render web service, Python runtime, build command pip install -r requirements.txt, start command uvicorn app.main:app --host 0.0.0.0 --port $PORT, health check /healthz. Deploy after selecting the intended Render account/workspace. No URL is valid until provider success and a public HTTP health check.