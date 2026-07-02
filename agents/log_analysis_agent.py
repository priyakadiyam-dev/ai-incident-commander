# Log Analysis Agent - Detects errors and anomalies in pipeline logs
import json
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile"
)

def analyze_logs(incident: dict) -> dict:
    logs = "\n".join(incident["logs"])
    
    prompt = f"""
You are a data engineering expert analyzing pipeline logs.

Incident Type: {incident["type"]}
Pipeline: {incident["pipeline"]}
Description: {incident["description"]}

Logs:
{logs}

Analyze these logs and return a JSON response with:
- errors_found: list of errors detected
- anomaly_summary: brief summary of what went wrong
- severity_score: number from 1-10
- affected_components: list of affected systems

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
            "errors_found": ["Parse error"],
            "anomaly_summary": response.content,
            "severity_score": 5,
            "affected_components": ["unknown"]
        }
    
    print(f"✅ Log Analysis complete for {incident['pipeline']}")
    return result

if __name__ == "__main__":
    with open("data/mock_incidents/incidents.json") as f:
        incidents = json.load(f)
    
    result = analyze_logs(incidents[0])
    print(json.dumps(result, indent=2))