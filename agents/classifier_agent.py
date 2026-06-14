from __future__ import annotations

from core.utils import extract_ticket_number

THANKS_WORDS = [
    "thank you",
    "thanks",
    "appreciate",
    "grateful",
]

POSITIVE_CONTEXT = [
    "resolved",
    "helpful",
    "great service",
    "excellent",
    "happy with",
    "quick support",
    "sorted out",
]

NEGATIVE_KEYWORDS = [
    "not working",
    "hasn't arrived",
    "still hasn't arrived",
    "delayed",
    "complaint",
    "problem",
    "disappointed",
    "angry",
    "unresolved",
    "frustrated",
    "failed",
    "error",
    "declined",
    "blocked",
    "still waiting",
    "pending",
]

QUERY_KEYWORDS = [
    "ticket",
    "status",
    "check",
    "update",
    "could you check",
    "what is the status",
    "can you tell",
    "track",
]


def classify_message(message: str) -> str:
    """Classify a customer message into Positive Feedback, Negative Feedback, or Query."""
    msg = message.lower().strip()

    if extract_ticket_number(msg) is not None:
        return "Query"

    if any(keyword in msg for keyword in QUERY_KEYWORDS):
        return "Query"

    has_thanks = any(keyword in msg for keyword in THANKS_WORDS)
    has_positive_context = any(keyword in msg for keyword in POSITIVE_CONTEXT)
    has_negative = any(keyword in msg for keyword in NEGATIVE_KEYWORDS)

    if has_thanks and (has_positive_context or not has_negative):
        return "Positive Feedback"

    if has_negative:
        return "Negative Feedback"

    if "?" in msg:
        return "Query"

    return "Negative Feedback"
