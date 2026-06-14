from __future__ import annotations

from agents.classifier_agent import classify_message
from agents.feedback_agent import handle_negative_feedback, handle_positive_feedback
from agents.query_agent import handle_query
from database.db import insert_log


def route_message(message: str) -> dict:
    classification = classify_message(message)

    if classification == "Positive Feedback":
        result = handle_positive_feedback(message)
        routed_agent = "Positive Feedback Handler"
    elif classification == "Negative Feedback":
        result = handle_negative_feedback(message)
        routed_agent = "Negative Feedback Handler"
    else:
        result = handle_query(message)
        routed_agent = "Query Handler"

    insert_log(
        user_message=message,
        classification=classification,
        routed_agent=routed_agent,
        response_text=result["response"],
        ticket_number=result.get("ticket_number"),
        success=1,
    )

    return {
        "classification": classification,
        "agent": routed_agent,
        "response": result["response"],
        "ticket_number": result.get("ticket_number"),
    }
