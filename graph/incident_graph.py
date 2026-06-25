import json
from typing import TypedDict
from langgraph.graph import StateGraph, END
from agents.log_analysis_agent import analyze_logs
from agents.root_cause_agent import analyze_root_cause
from agents.runbook_agent import retrieve_runbook
from agents.remediation_agent import generate_remediation
from agents.communication_agent import generate_communication

class IncidentState(TypedDict):
    incident: dict
    log_analysis: dict
    root_cause: dict
    runbook: dict
    remediation: dict
    communication: dict
    requires_escalation: bool

def log_analysis_node(state: IncidentState) -> IncidentState:
    print("\n🔍 Running Log Analysis Agent...")
    state["log_analysis"] = analyze_logs(state["incident"])
    return state

def root_cause_node(state: IncidentState) -> IncidentState:
    print("\n🧬 Running Root Cause Agent...")
    state["root_cause"] = analyze_root_cause(state["incident"], state["log_analysis"])
    return state

def runbook_node(state: IncidentState) -> IncidentState:
    print("\n📚 Running Runbook Retrieval Agent...")
    state["runbook"] = retrieve_runbook(state["root_cause"], state["incident"])
    return state

def remediation_node(state: IncidentState) -> IncidentState:
    print("\n🔧 Running Remediation Agent...")
    state["remediation"] = generate_remediation(state["incident"], state["root_cause"], state["runbook"])
    return state

def communication_node(state: IncidentState) -> IncidentState:
    print("\n📣 Running Communication Agent...")
    state["communication"] = generate_communication(
        state["incident"],
        state["log_analysis"],
        state["root_cause"],
        state["runbook"],
        state["remediation"]
    )
    state["requires_escalation"] = state["remediation"].get("requires_human_approval", False)
    return state

def should_escalate(state: IncidentState) -> str:
    if state["requires_escalation"]:
        print("\n🚨 HIGH RISK — Escalating to human review!")
        return "escalate"
    return "end"

def build_graph():
    graph = StateGraph(IncidentState)

    graph.add_node("log_analysis", log_analysis_node)
    graph.add_node("root_cause", root_cause_node)
    graph.add_node("runbook", runbook_node)
    graph.add_node("remediation", remediation_node)
    graph.add_node("communication", communication_node)

    graph.set_entry_point("log_analysis")
    graph.add_edge("log_analysis", "root_cause")
    graph.add_edge("root_cause", "runbook")
    graph.add_edge("runbook", "remediation")
    graph.add_edge("remediation", "communication")
    graph.add_conditional_edges("communication", should_escalate, {"escalate": END, "end": END})

    return graph.compile()

if __name__ == "__main__":
    with open("data/mock_incidents/incidents.json") as f:
        incidents = json.load(f)

    graph = build_graph()

    initial_state = IncidentState(
        incident=incidents[0],
        log_analysis={},
        root_cause={},
        runbook={},
        remediation={},
        communication={},
        requires_escalation=False
    )

    print("🚨 Starting AI Incident Commander...\n")
    result = graph.invoke(initial_state)

    print("\n" + "="*60)
    print("FINAL INCIDENT REPORT")
    print("="*60)
    print(f"\n📋 EXECUTIVE SUMMARY:\n{result['communication']['executive_summary']}")
    print(f"\n🔍 ROOT CAUSE:\n{result['root_cause']['root_cause']}")
    print(f"\n📚 RUNBOOK USED:\n{result['runbook']['runbook_title']}")
    print(f"\n🔧 REMEDIATION STEPS:")
    steps = result['remediation'].get('steps', [])
    if isinstance(steps, list):
        for step in steps:
            print(f"  - {step}")
    else:
        print(f"  {steps}")
    print(f"\n🚨 REQUIRES ESCALATION: {result['requires_escalation']}")    
    