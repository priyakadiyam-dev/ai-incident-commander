import json
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile"
)

def generate_remediation(incident: dict, root_cause: dict, runbook: dict) -> dict:
    prompt = f"""
You are a senior data engineering expert generating remediation steps.

Incident: {incident["pipeline"]}
Root Cause: {root_cause["root_cause"]}
Priority: {root_cause["recommended_priority"]}

Relevant Runbook:
{runbook["runbook_content"]}

Generate a remediation plan and return a JSON response with:
- steps: list of strings (plain text steps, no numbering, no markdown)
- risk_level: one of [LOW, MEDIUM, HIGH]
- estimated_resolution_time: estimated time to resolve
- requires_human_approval: true if HIGH risk, false otherwise
- business_impact: brief description of business impact

IMPORTANT: Return ONLY a raw JSON object. No markdown, no code blocks, no backticks, no numbering.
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
            "steps": [response.content],
            "risk_level": "HIGH",
            "estimated_resolution_time": "2-4 hours",
            "requires_human_approval": True,
            "business_impact": "Unknown"
        }

    print(f"✅ Remediation plan generated for {incident['pipeline']}")
    return result

if __name__ == "__main__":
    with open("data/mock_incidents/incidents.json") as f:
        incidents = json.load(f)

    mock_root_cause = {
        "root_cause": "Schema change in source system caused type mismatch on customer_id column",
        "confidence_score": 0.9,
        "contributing_factors": ["No migration plan", "Schema drift"],
        "incident_category": "schema_change",
        "recommended_priority": "HIGH"
    }

    mock_runbook = {
        "runbook_title": "Schema Change Incident Response",
        "runbook_id": "RB-001",
        "runbook_content": "When a schema change incident occurs: 1. Immediately pause all downstream pipelines. 2. Run schema validation script. 3. Apply migration script. 4. Resume pipeline with backfill flag.",
        "citation_score": 0.54
    }

    result = generate_remediation(incidents[0], mock_root_cause, mock_runbook)
    print(json.dumps(result, indent=2))