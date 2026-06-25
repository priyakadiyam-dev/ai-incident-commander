# 🚨 AI Incident Commander for Enterprise Data Operations

> **A multi-agent AI system that detects data pipeline failures, investigates root causes, retrieves runbooks, and generates remediation plans — autonomously.**

![Python](https://img.shields.io/badge/Python-3.11-blue?style=flat-square&logo=python)
![LangGraph](https://img.shields.io/badge/LangGraph-Agent%20Orchestration-green?style=flat-square)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-teal?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red?style=flat-square)
![FAISS](https://img.shields.io/badge/FAISS-Vector%20Store-orange?style=flat-square)
![AWS](https://img.shields.io/badge/AWS-Cloud-yellow?style=flat-square&logo=amazon-aws)

---

## 🧠 What It Does

When a data pipeline fails, engineering teams typically spend hours manually:

- Digging through logs
- Cross-referencing Runbooks
- Identifying root causes
- Writing incident summaries
- Notifying stakeholders

**AI Incident Commander automates this entire workflow** using a multi-agent LangGraph system that investigates, explains, and resolves incidents in minutes.

---

## 🏗️ System Architecture

```
Incident Trigger
      │
      ▼
┌─────────────────────┐
│   Supervisor Agent  │  ◄── Routes, coordinates, manages state
└────────┬────────────┘
         │
    ┌────┴──────────────────────────────────────┐
    │                                           │
    ▼                                           ▼
┌──────────────┐                     ┌──────────────────┐
│  Log Analysis │                    │  Root Cause Agent │
│     Agent     │                    │                   │
│               │                    │  Investigates:    │
│  Detects:     │                    │  - Schema diffs   │
│  - Errors     │                    │  - Null spikes    │
│  - Anomalies  │                    │  - API timeouts   │
│  - SLA breach │                    │  - SQL failures   │
└──────────────┘                     └──────────────────┘
         │                                     │
         └──────────────┬──────────────────────┘
                        │
               ┌────────┴────────┐
               │                 │
               ▼                 ▼
    ┌─────────────────┐  ┌──────────────────┐
    │  Runbook Agent  │  │ Remediation Agent│
    │                 │  │                  │
    │  RAG retrieval  │  │  Generates:      │
    │  from FAISS /   │  │  - Fix steps     │
    │  Chroma store   │  │  - Code patches  │
    │  + citations    │  │  - Priority rank │
    └─────────────────┘  └──────────────────┘
               │                 │
               └────────┬────────┘
                        │
                        ▼
            ┌───────────────────────┐
            │  Communication Agent  │
            │                       │
            │  Produces:            │
            │  - Executive summary  │
            │  - Engineering report │
            │  - Stakeholder update │
            └───────────────────────┘
```

---

## 🎯 Incident Types Covered (MVP)

| Incident Type | Trigger Example | Root Cause Logic |
|---|---|---|
| **Schema Change** | Column `customer_id` type changed from INT to STRING | Detect schema drift via metadata comparison |
| **Data Quality** | Null rate spiked from 0.2% → 34% on `transaction_amount` | Statistical anomaly detection on field distributions |
| **Pipeline Timeout** | Airflow DAG `daily_sales_load` exceeded SLA by 47 min | Log analysis + upstream dependency tracing |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Agent Orchestration** | LangGraph |
| **LLM Framework** | LangChain |
| **LLM Provider** | OpenAI GPT-4o / Groq (Llama 3) |
| **Vector Store** | FAISS / Chroma |
| **Backend API** | FastAPI |
| **Frontend** | Streamlit |
| **Database** | PostgreSQL (incident history) |
| **Pipeline Simulation** | Python + SQLite mock data |
| **Deployment** | Docker + Render / Google Cloud Run |
| **Monitoring** | LangSmith (agent trace observability) |

---

## 📁 Project Structure

```
ai-incident-commander/
│
├── agents/
│   ├── supervisor_agent.py        # Routes tasks, manages LangGraph state
│   ├── log_analysis_agent.py      # Parses logs, detects anomalies
│   ├── root_cause_agent.py        # Identifies probable root cause
│   ├── runbook_agent.py           # RAG retrieval from runbook store
│   ├── remediation_agent.py       # Generates fix recommendations
│   └── communication_agent.py    # Produces executive + engineering summaries
│
├── graph/
│   └── incident_graph.py          # LangGraph workflow definition
│
├── data/
│   ├── mock_incidents/            # Simulated pipeline failure scenarios
│   ├── runbooks/                  # Source runbook documents (PDF/MD)
│   └── vector_store/              # FAISS index files
│
├── api/
│   └── main.py                    # FastAPI backend
│
├── ui/
│   └── app.py                     # Streamlit frontend
│
├── evaluation/
│   ├── test_cases.json            # Ground truth for agent output eval
│   └── eval_runner.py             # Automated evaluation pipeline
│
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
│
├── .env.example
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

```bash
Python 3.11+
Docker (optional)
OpenAI API key or Groq API key
```

### Installation

```bash
git clone https://github.com/priyakadiyam-dev/ai-incident-commander
cd ai-incident-commander
pip install -r requirements.txt
cp .env.example .env
# Add your API keys to .env
```

### Run Locally

```bash
# Start the FastAPI backend
uvicorn api.main:app --reload

# Start the Streamlit UI
streamlit run ui/app.py
```

### Trigger a Sample Incident

```bash
curl -X POST http://localhost:8000/incident \
  -H "Content-Type: application/json" \
  -d '{"type": "schema_change", "pipeline": "daily_customer_transactions", "description": "Column customer_id changed from INT to STRING at 2024-01-15 02:14 UTC"}'
```

---

## 📊 Sample Output

```
╔══════════════════════════════════════════════════════════╗
║          INCIDENT REPORT — IR-2024-0042                 ║
╠══════════════════════════════════════════════════════════╣
║  Pipeline:     daily_customer_transactions               ║
║  Detected At:  2024-01-15 02:14 UTC                     ║
║  Severity:     HIGH                                      ║
╠══════════════════════════════════════════════════════════╣
║  ROOT CAUSE (Confidence: 91%)                            ║
║  Schema change: customer_id type mismatch                ║
║  Source system updated field type without migration      ║
╠══════════════════════════════════════════════════════════╣
║  RUNBOOK RETRIEVED                                       ║
║  "Schema Change Incident Response v2.3" — Runbook #14   ║
║  Citation match score: 0.87                              ║
╠══════════════════════════════════════════════════════════╣
║  REMEDIATION STEPS                                       ║
║  1. Pause downstream DAGs                                ║
║  2. Run schema validation script (schema_check.py)       ║
║  3. Apply migration: ALTER TABLE ... MODIFY COLUMN ...   ║
║  4. Re-run failed pipeline with --backfill flag          ║
║  5. Notify data consumers of 2-hour delay                ║
╠══════════════════════════════════════════════════════════╣
║  BUSINESS IMPACT                                         ║
║  Estimated 2-3 hour delay to morning sales dashboard     ║
║  3 downstream pipelines paused as precaution             ║
╠══════════════════════════════════════════════════════════╣
║  ESCALATION: Human review recommended before Step 3     ║
╚══════════════════════════════════════════════════════════╝
```

---

## 🔍 Key Design Decisions

### Why LangGraph over a single LLM call?
Each agent has a distinct responsibility and can fail independently. LangGraph's state graph allows retries at the agent level, not the whole pipeline. This mirrors how real incident response teams work.

### Why RAG for Runbook retrieval?
Runbooks are long, evolving documents. Embedding + retrieval gives us citation scores and grounding verification — critical for production AI systems where trust matters.

### Human-in-the-Loop Escalation
Remediation steps above a configurable risk threshold route to human review before execution. This is essential for production AI in enterprise settings.

### Observability
All agent traces are captured via LangSmith. Every decision, tool call, and confidence score is logged — making this system debuggable and auditable.

---

## 📈 Evaluation

Agent outputs are evaluated against ground truth using:

- **Retrieval relevance** — Is the retrieved runbook the correct one?
- **Root cause accuracy** — Does the identified cause match the ground truth?
- **Remediation completeness** — Are all critical steps present?
- **Confidence calibration** — Are confidence scores meaningful?

```bash
python evaluation/eval_runner.py --scenario schema_change
```

---

## 🗺️ Roadmap

- [ ] Add Slack/PagerDuty integration for automated notifications
- [ ] Support Airflow log ingestion via REST API
- [ ] Add historical incident similarity search
- [ ] Build A/B evaluation framework for LLM providers
- [ ] Add streaming responses to Streamlit UI

---

## 👩‍💻 Author

**Pallavi Kadiyam** — Applied AI Engineer  
[LinkedIn](https://www.linkedin.com/in/pallavikadiyam-data-ai) | [GitHub](https://github.com/priyakadiyam-dev)

Built to demonstrate production-grade multi-agent AI system design for enterprise data operations.

---

## 📄 License

MIT License
