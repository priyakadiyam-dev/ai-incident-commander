import json
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile"
)

def generate_communication(incident: dict, log_analysis: dict, root_cause: dict, runbook: dict, remediation: dict) -> dict:
    prompt = f"""
You are a senior data engineering lead writing incident reports.

Incident ID: {incident["id"]}
Pipeline: {incident["pipeline"]}
Severity: {incident["severity"]}
Timestamp: {incident["timestamp"]}

Root Cause: {root_cause["root_cause"]}
Confidence: {root_cause["confidence_score"]}
Remediation Steps: {json.dumps(remediation["steps"])}
Business Impact: {remediation["business_impact"]}
Estimated Resolution: {remediation["estimated_resolution_time"]}
Runbook Used: {runbook["runbook_title"]}

Generate two reports and return a JSON response with:
- engineering_report: detailed technical report for engineers (3-4 sentences)
- executive_summary: plain language summary for business stakeholders (2-3 sentences)
- incident_timeline: list of key events with timestamps
- next_actions: list of 3 immediate next actions

Return ONLY valid JSON, no explanation.
"""

    response = llm.invoke(prompt)

    try:
        clean = response.content.strip()
        if "```json" in clean:
            clean = clean.split("```json")[1].split("```")[0].strip()
        elif "```" in clean:
            clean = clean.split("```")[1].split("```")[0].strip()
        result = json.loads(clean)
    except:
        result = {
            "engineering_report": response.content,
            "executive_summary": "Incident occurred and is being investigated.",
            "incident_timeline": [],
            "next_actions": ["Investigate", "Fix", "Monitor"]
        }

    print(f"✅ Communication report generated for {incident['id']}")
    return result

if __name__ == "__main__":
    with open("data/mock_incidents/incidents.json") as f:
        incidents = json.load(f)

    mock_log = {"errors_found": ["Schema validation failed"], "severity_score": 8}
    mock_root_cause = {"root_cause": "Schema change caused type mismatch", "confidence_score": 0.9, "recommended_priority": "HIGH"}
    mock_runbook = {"runbook_title": "Schema Change Incident Response", "citation_score": 0.54}
    mock_remediation = {
        "steps": ["Pause pipelines", "Run validation", "Apply migration", "Resume with backfill"],
        "risk_level": "HIGH",
        "estimated_resolution_time": "2 hours",
        "requires_human_approval": True,
        "business_impact": "Delayed customer transaction data"
    }

    result = generate_communication(incidents[0], mock_log, mock_root_cause, mock_runbook, mock_remediation)
    print(json.dumps(result, indent=2))