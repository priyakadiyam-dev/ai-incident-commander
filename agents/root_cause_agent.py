import json
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile"
)

def analyze_root_cause(incident: dict, log_analysis: dict) -> dict:
    prompt = f"""
You are a senior data engineering expert identifying root causes of pipeline failures.

Incident Type: {incident["type"]}
Pipeline: {incident["pipeline"]}
Description: {incident["description"]}

Log Analysis Results:
{json.dumps(log_analysis, indent=2)}

Based on this information, identify the root cause and return a JSON response with:
- root_cause: clear one sentence root cause
- confidence_score: number from 0.0 to 1.0
- contributing_factors: list of factors that led to this incident
- incident_category: one of [schema_change, data_quality, pipeline_timeout]
- recommended_priority: one of [LOW, MEDIUM, HIGH, CRITICAL]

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
            "root_cause": response.content,
            "confidence_score": 0.5,
            "contributing_factors": ["unknown"],
            "incident_category": incident["type"],
            "recommended_priority": "HIGH"
        }

    print(f"✅ Root Cause Analysis complete for {incident['pipeline']}")
    return result

if __name__ == "__main__":
    with open("data/mock_incidents/incidents.json") as f:
        incidents = json.load(f)

    mock_log_analysis = {
        "errors_found": ["Schema validation failed: customer_id expected INT got STRING"],
        "anomaly_summary": "Pipeline failed due to schema change in source system",
        "severity_score": 8,
        "affected_components": ["daily_customer_transactions", "sales_summary", "customer_360"]
    }

    result = analyze_root_cause(incidents[0], mock_log_analysis)
    print(json.dumps(result, indent=2))