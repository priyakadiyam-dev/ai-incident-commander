import streamlit as st
import json
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from graph.incident_graph import build_graph, IncidentState

st.set_page_config(page_title="AI Incident Commander", page_icon="🚨", layout="wide")

st.title("🚨 AI Incident Commander")
st.markdown("**Multi-Agent AI System for Enterprise Data Pipeline Incident Response**")
st.divider()

with open("data/mock_incidents/incidents.json") as f:
    incidents = json.load(f)

incident_options = {f"{i['id']} — {i['pipeline']} ({i['type']})": i for i in incidents}

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("🎯 Select Incident")
    selected = st.selectbox("Choose an incident to investigate:", list(incident_options.keys()))
    incident = incident_options[selected]

    st.markdown(f"**Pipeline:** `{incident['pipeline']}`")
    st.markdown(f"**Type:** `{incident['type']}`")
    st.markdown(f"**Severity:** `{incident['severity']}`")
    st.markdown(f"**Timestamp:** `{incident['timestamp']}`")
    st.markdown(f"**Description:** {incident['description']}")

    st.subheader("📋 Logs")
    for log in incident["logs"]:
        if "ERROR" in log:
            st.error(log)
        elif "WARNING" in log:
            st.warning(log)
        else:
            st.info(log)

    run = st.button("🚀 Run AI Incident Commander", type="primary", use_container_width=True)

with col2:
    if run:
        st.subheader("🤖 Agent Execution")

        with st.status("Running multi-agent pipeline...", expanded=True) as status:
            st.write("🔍 Log Analysis Agent running...")
            st.write("🧬 Root Cause Agent running...")
            st.write("📚 Runbook Retrieval Agent running...")
            st.write("🔧 Remediation Agent running...")
            st.write("📣 Communication Agent running...")

            graph = build_graph()
            initial_state = IncidentState(
                incident=incident,
                log_analysis={},
                root_cause={},
                runbook={},
                remediation={},
                communication={},
                requires_escalation=False
            )
            result = graph.invoke(initial_state)
            status.update(label="✅ All agents completed!", state="complete")

        st.divider()

        col_a, col_b, col_c = st.columns(3)
        with col_a:
            confidence = result["root_cause"].get("confidence_score", 0)
            st.metric("Confidence Score", f"{confidence:.0%}")
        with col_b:
            st.metric("Risk Level", result["remediation"].get("risk_level", "N/A"))
        with col_c:
            st.metric("Resolution Time", result["remediation"].get("estimated_resolution_time", "N/A"))

        st.divider()

        st.subheader("📋 Executive Summary")
        st.info(result["communication"]["executive_summary"])

        st.subheader("🔍 Root Cause")
        st.error(result["root_cause"]["root_cause"])

        col_d, col_e = st.columns(2)

        with col_d:
            st.subheader("📚 Runbook Retrieved")
            st.success(f"**{result['runbook']['runbook_title']}**")
            st.markdown(f"Citation Score: `{result['runbook']['citation_score']:.2f}`")
            with st.expander("View Runbook Content"):
                st.write(result["runbook"]["runbook_content"])

        with col_e:
            st.subheader("🔧 Remediation Steps")
            steps = result["remediation"].get("steps", [])
            for i, step in enumerate(steps, 1):
                st.markdown(f"**{i}.** {step}")

        st.divider()

        if result["requires_escalation"]:
            st.error("🚨 HIGH RISK — Human approval required before executing remediation!")
            col_approve, col_reject = st.columns(2)
            with col_approve:
                st.button("✅ Approve Remediation", type="primary", use_container_width=True)
            with col_reject:
                st.button("❌ Reject & Escalate", use_container_width=True)

        st.subheader("📰 Engineering Report")
        with st.expander("View Full Engineering Report"):
            st.write(result["communication"]["engineering_report"])

        st.subheader("⏱️ Incident Timeline")
        for event in result["communication"].get("incident_timeline", []):
            st.markdown(f"- {event}")

        st.subheader("✅ Next Actions")
        for action in result["communication"].get("next_actions", []):
            st.markdown(f"- {action}")
    else:
        st.markdown("### 👈 Select an incident and click Run")
        st.markdown("The AI system will:")
        st.markdown("- 🔍 Analyze pipeline logs")
        st.markdown("- 🧬 Identify root cause")
        st.markdown("- 📚 Retrieve relevant runbook")
        st.markdown("- 🔧 Generate remediation steps")
        st.markdown("- 📣 Create incident reports")
        st.markdown("- 🚨 Flag high-risk actions for human review")
        