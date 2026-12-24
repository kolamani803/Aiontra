"""Deterministic synthetic domain fixtures and cross-platform correlation."""
from datetime import datetime, timezone
from uuid import uuid4

SCENARIOS = {
 "storage-latency": ("Storage latency cascade","critical","Application latency, host I/O wait and storage response time are elevated.",[
  ("Dynatrace","service_latency","checkout-api",1850,"ms"),("OpenShift","pod_cpu_throttle","checkout-api-7d9c",34,"%"),("VMware","host_iowait","esx-prod-04",29,"%"),("NetApp ONTAP","volume_latency","vol-prod-db-01",42,"ms"),("Prometheus","disk_queue_depth","prod-db-node-01",18,"queue")],
  [("Storage latency is a likely contributing factor",.91,"Volume latency, host I/O wait and disk queue depth are elevated in the same dependency path.",[0,2,3,4]),("Application CPU throttling may amplify the impact",.68,"Workload throttling is observed too; evidence does not establish it as the initiating cause.",[0,1])]),
 "high-cpu": ("Compute saturation","high","Workload surge coincides with node CPU pressure and service latency.",[
  ("OpenShift","node_cpu","worker-03",96,"%"),("Prometheus","container_cpu","payments-worker",920,"mCPU"),("Dynatrace","service_latency","payments-api",980,"ms")],
  [("Compute saturation is impacting payments",.88,"Node and container CPU pressure coincide with elevated service latency.",[0,1,2])]),
 "network-degradation": ("Network degradation","high","Packet loss and retransmits are affecting service-to-service traffic.",[
  ("Prometheus","packet_loss","vlan-app-prod",8.2,"%"),("VMware","nic_retransmits","edge-esx-02",1200,"packets/min"),("Dynatrace","service_errors","inventory-api",4.8,"%")],
  [("Network path degradation is affecting inventory",.86,"Packet loss, NIC retransmits and application errors align across the observed path.",[0,1,2])]),
 "certificate-expiry": ("Certificate expiry","medium","A certificate nearing expiry is associated with TLS handshake failures.",[
  ("Kubernetes","certificate_expiry","edge-gateway-tls",2,"days remaining"),("Prometheus","tls_handshake_errors","gateway-ingress",23,"errors/min")],
  [("Certificate lifecycle requires immediate attention",.95,"Expiry proximity and handshake errors are both directly observed.",[0,1])]),
 "deployment-regression": ("Deployment regression","high","A recent deployment is temporally associated with increased error rate.",[
  ("ServiceNow","change_completed","CHG004821",1,"change"),("OpenShift","rollout_revision","catalog-api",42,"revision"),("Dynatrace","error_rate","catalog-api",12.4,"%")],
  [("Latest rollout is temporally correlated with errors",.82,"Change, rollout and error increase are close in time. Temporal proximity alone does not prove causation.",[0,1,2])]),
 "cascading-impact": ("Cascading service impact","critical","A shared dependency issue is associated with degradation across business services.",[
  ("AWS","dependency_timeout","orders-db-proxy",42,"timeouts/min"),("OpenShift","pod_restarts","orders-api",14,"restarts/10m"),("Dynatrace","service_degradation","checkout-web",61,"score"),("ServiceNow","incident_opened","INC009182",1,"incident")],
  [("Shared database proxy may be a common dependency",.84,"Multiple impacted services share a dependency path to the database proxy; verify topology and changes.",[0,1,2])])
}
CONNECTORS = [
 {"id":"ocp","name":"OpenShift","category":"Kubernetes","status":"healthy","capabilities":12,"mode":"SIMULATED"},
 {"id":"vmw","name":"VMware vSphere","category":"Compute","status":"healthy","capabilities":9,"mode":"SIMULATED"},
 {"id":"ontap","name":"NetApp ONTAP","category":"Storage","status":"degraded","capabilities":7,"mode":"SIMULATED"},
 {"id":"aws","name":"AWS","category":"Cloud","status":"healthy","capabilities":15,"mode":"SIMULATED"},
 {"id":"dyn","name":"Dynatrace","category":"Observability","status":"healthy","capabilities":8,"mode":"SIMULATED"},
 {"id":"snow","name":"ServiceNow","category":"ITSM","status":"healthy","capabilities":6,"mode":"SIMULATED"}]
CAPABILITIES = [
 {"id":"cap-001","semantic_name":"compute.utilization.read","original_tool":"get_node_metrics","connector":"OpenShift","domain":"compute","operation":"read","risk":"low","verified":True},
 {"id":"cap-002","semantic_name":"storage.latency.read","original_tool":"volume_performance_get","connector":"NetApp ONTAP","domain":"storage","operation":"read","risk":"low","verified":True},
 {"id":"cap-003","semantic_name":"virtualization.host_health.read","original_tool":"host_summary","connector":"VMware vSphere","domain":"compute","operation":"read","risk":"low","verified":True},
 {"id":"cap-004","semantic_name":"observability.service_health.read","original_tool":"query_service_health","connector":"Dynatrace","domain":"observability","operation":"read","risk":"low","verified":True},
 {"id":"cap-005","semantic_name":"incident.create","original_tool":"create_incident","connector":"ServiceNow","domain":"itsm","operation":"write","risk":"high","verified":False}]
AGENTS = [
 {"name":"Infrastructure Investigator","domain":"Compute & Kubernetes","tasks":18,"success":96},
 {"name":"Storage Intelligence Agent","domain":"Enterprise Storage","tasks":12,"success":94},
 {"name":"Service Reliability Agent","domain":"Observability & SRE","tasks":24,"success":98},
 {"name":"Change Risk Analyst","domain":"ITSM & Change","tasks":9,"success":91}]

def snapshot(scenario_id="storage-latency"):
 if scenario_id not in SCENARIOS: raise KeyError(scenario_id)
 name,severity,summary,raw,hypotheses=SCENARIOS[scenario_id]
 events=[{"id":f"evt-{scenario_id}-{i+1}","source":src,"kind":kind,"resource":resource,"value":value,"unit":unit,"observed":f"{i+2} min ago"} for i,(src,kind,resource,value,unit) in enumerate(raw)]
 ranked=[{"title":title,"confidence":confidence,"status":"evidence-ranked hypothesis","explanation":why,"evidence":[events[i]["id"] for i in ids]} for title,confidence,why,ids in hypotheses]
 return {"mode":"SIMULATION","tenant":{"id":"demo-org","name":"AIONTHRA Demo Organization"},"environment":"Production-like Demo Environment","scenario_id":scenario_id,"scenario":name,"severity":severity,"summary":summary,"connectors":CONNECTORS,"capabilities":CAPABILITIES,"agents":AGENTS,"events":events,"hypotheses":ranked,"metrics":{"active_incidents":3 if severity in ("critical","high") else 1,"connected_systems":len(CONNECTORS),"discovered_capabilities":len(CAPABILITIES),"active_agents":len(AGENTS)},"generated_at":datetime.now(timezone.utc).isoformat()}

def graph(scenario_id="storage-latency"):
 data=snapshot(scenario_id); nodes=[{"id":"service-root","label":"Business service","type":"service","source":"Synthetic topology","confidence":.99}]; edges=[]
 for event in data["events"]:
  nodes.append({"id":event["id"],"label":event["resource"],"type":event["kind"],"source":event["source"],"confidence":.97})
  edges.append({"from":"service-root","to":event["id"],"relation":"OBSERVED_WITH","provenance":"Synthetic scenario topology","confidence":.82})
 return {"mode":"SIMULATION","nodes":nodes,"edges":edges}

def new_approval(action,target,parameters):
 return {"id":str(uuid4()),"action":action,"target":target,"parameters":parameters,"status":"pending","mode":"SIMULATION","created_at":datetime.now(timezone.utc).isoformat(),"binding":"demo-bound-approval-v1"}
