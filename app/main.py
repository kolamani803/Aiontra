import os
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from . import domain

BASE=Path(__file__).parent
app=FastAPI(title="AIONTHRA Enterprise AI Operating System",version="0.1.0",description="Governed enterprise intelligence. Demo data is synthetic.")
approvals={}
class ApprovalRequest(BaseModel):
 action:str=Field(min_length=3,max_length=100)
 target:str=Field(min_length=2,max_length=200)
 parameters:dict=Field(default_factory=dict)
class ApprovalDecision(BaseModel):
 approval_id:str
 decision:str=Field(pattern="^(approve|reject)$")
 binding:str
@app.get("/",include_in_schema=False)
def home(): return FileResponse(BASE/"static"/"index.html")
@app.get("/healthz")
def health(): return {"status":"ok","service":"aionthra-api","version":app.version,"mode":"SIMULATION"}
@app.get("/api/v1/system")
def system(): return {"product":"AIONTHRA","version":app.version,"environment":os.getenv("AIONTHRA_ENV","development"),"demo_mode":True,"live_connectors_enabled":False,"live_actions_enabled":False}
@app.get("/api/v1/scenarios")
def scenarios(): return [{"id":k,"name":v[0],"severity":v[1]} for k,v in domain.SCENARIOS.items()]
@app.get("/api/v1/overview")
def overview(scenario:str="storage-latency"):
 try:return domain.snapshot(scenario)
 except KeyError:raise HTTPException(404,"Unknown simulation scenario")
@app.get("/api/v1/graph")
def intelligence_graph(scenario:str="storage-latency"):
 try:return domain.graph(scenario)
 except KeyError:raise HTTPException(404,"Unknown simulation scenario")
@app.get("/api/v1/connectors")
def connectors():return {"mode":"SIMULATION","items":domain.CONNECTORS}
@app.get("/api/v1/capabilities")
def capabilities():return {"mode":"SIMULATION","items":domain.CAPABILITIES}
@app.get("/api/v1/agents")
def agents():return {"mode":"SIMULATION","items":domain.AGENTS}
@app.post("/api/v1/approvals")
def request_approval(payload:ApprovalRequest):
 item=domain.new_approval(payload.action,payload.target,payload.parameters);approvals[item["id"]]=item;return item
@app.post("/api/v1/approvals/decision")
def decide_approval(payload:ApprovalDecision):
 item=approvals.get(payload.approval_id)
 if not item:raise HTTPException(404,"Approval not found")
 if payload.binding!=item["binding"]:raise HTTPException(409,"Approval binding mismatch; request a new approval")
 if item["status"]!="pending":raise HTTPException(409,"Approval is no longer pending")
 item["status"]="approved_simulation_only" if payload.decision=="approve" else "rejected"
 item["execution"]="No live execution path is configured. This decision only changes the simulation record."
 return item
