from __future__ import annotations

from typing import Optional, TypedDict

from agents.classifier_agent import classify_message
from agents.feedback_agent import handle_negative_feedback, handle_positive_feedback
from agents.query_agent import handle_query

try:
    from langgraph.graph import END, StateGraph
except Exception:  # pragma: no cover
    END = None
    StateGraph = None


class AgentState(TypedDict):
    message: str
    classification: str
    response: str
    ticket_number: Optional[int]



def build_workflow():
    """Build an optional LangGraph workflow. Returns None if LangGraph is unavailable."""
    if StateGraph is None:
        return None

    def classify_node(state: AgentState):
        state["classification"] = classify_message(state["message"])
        return state

    def positive_node(state: AgentState):
        result = handle_positive_feedback(state["message"])
        state["response"] = result["response"]
        state["ticket_number"] = result["ticket_number"]
        return state

    def negative_node(state: AgentState):
        result = handle_negative_feedback(state["message"])
        state["response"] = result["response"]
        state["ticket_number"] = result["ticket_number"]
        return state

    def query_node(state: AgentState):
        result = handle_query(state["message"])
        state["response"] = result["response"]
        state["ticket_number"] = result["ticket_number"]
        return state

    def route_condition(state: AgentState):
        if state["classification"] == "Positive Feedback":
            return "positive"
        if state["classification"] == "Negative Feedback":
            return "negative"
        return "query"

    graph = StateGraph(AgentState)
    graph.add_node("classifier", classify_node)
    graph.add_node("positive", positive_node)
    graph.add_node("negative", negative_node)
    graph.add_node("query", query_node)
    graph.set_entry_point("classifier")
    graph.add_conditional_edges(
        "classifier",
        route_condition,
        {"positive": "positive", "negative": "negative", "query": "query"},
    )
    graph.add_edge("positive", END)
    graph.add_edge("negative", END)
    graph.add_edge("query", END)
    return graph.compile()
