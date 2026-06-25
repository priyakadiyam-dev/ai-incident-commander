import json
import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
import os

load_dotenv()

model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve_runbook(root_cause: dict, incident: dict) -> dict:
    index = faiss.read_index("data/vector_store/runbooks.index")
    with open("data/vector_store/metadata.pkl", "rb") as f:
        store = pickle.load(f)

    query = f"{incident['type']} {root_cause['root_cause']}"
    query_embedding = model.encode([query], convert_to_numpy=True)

    distances, indices = index.search(query_embedding, k=1)

    best_idx = indices[0][0]
    best_distance = distances[0][0]
    citation_score = float(round(1 / (1 + best_distance), 2))

    result = {
        "runbook_title": store["metadata"][best_idx]["title"],
        "runbook_id": store["metadata"][best_idx]["id"],
        "runbook_content": store["texts"][best_idx],
        "citation_score": citation_score,
        "incident_type_match": store["metadata"][best_idx]["incident_type"]
    }

    print(f"✅ Runbook retrieved: {result['runbook_title']} (score: {citation_score})")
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

    result = retrieve_runbook(mock_root_cause, incidents[0])
    print(json.dumps(result, indent=2))